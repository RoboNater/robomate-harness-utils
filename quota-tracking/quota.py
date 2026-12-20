#!/usr/bin/env python3
"""quota.py - remaining subscription quota for Claude Code, Codex, Antigravity, OpenRouter.

Stdlib only (Python 3.9+). Works on Windows, Linux/WSL, macOS.

  python quota.py                      # table, all providers
  python quota.py -p claude,codex      # subset
  python quota.py --json               # machine-readable
  python quota.py --raw                # also dump raw provider responses (debugging)
  python quota.py -c                   # compact: name, % left, resets in
  python quota.py --fresh              # bypass the cache
  watch -n 60 python3 quota.py         # fine: results are cached (Claude 3 min), so
                                       # frequent reruns don't hammer the vendor endpoints

Cache: %LOCALAPPDATA%\\quota-py (Windows) or ~/.cache/quota-py. On an error or HTTP 429
the last good snapshot is shown (marked "cached Nm ago") and a 429 pauses that provider.

Sources (all undocumented / internal - may break when vendors change things):
  Claude      GET api.anthropic.com/api/oauth/usage   (token: ~/.claude/.credentials.json)
  Codex       `codex app-server` JSON-RPC account/rateLimits/read
  Antigravity language_server GetUserStatus           (app running; port and CSRF token
                                                       from ~/.gemini/antigravity/daemon/hub_*.json)
  OpenRouter  GET openrouter.ai/api/v1/key             (env OPENROUTER_API_KEY)
  OpenCode Go GET opencode.ai/zen/go/v1/usage          (env OPENCODE_API_KEY, else the key
                                                         the opencode CLI saved in auth.json)
  Zen         no endpoint exists - informational row only
"""
import argparse
import json
import os
import platform
import queue
import re
import shutil
import ssl
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

TIMEOUT = 10
IS_WIN = platform.system() == "Windows"
IS_MAC = platform.system() == "Darwin"
IS_WSL = (not IS_WIN and ("microsoft" in platform.release().lower()
                           or "WSL_DISTRO_NAME" in os.environ))


def win_exe(name, fallback):
    """Locate a Windows executable from WSL (PATH interop may be disabled)."""
    return shutil.which(name) or (fallback if os.path.exists(fallback) else None)


WIN_PS = "powershell" if IS_WIN else win_exe(
    "powershell.exe", "/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe")
WIN_CURL = win_exe("curl.exe", "/mnt/c/Windows/System32/curl.exe") if IS_WSL else None
WIN_CWD = "/mnt/c" if IS_WSL and os.path.isdir("/mnt/c") else None  # avoid UNC-cwd warnings


# ---------------------------------------------------------------- helpers
class HTTPStatusError(RuntimeError):
    def __init__(self, code, msg, retry_after=None):
        super().__init__(msg)
        self.code, self.retry_after = code, retry_after


def http_json(url, headers=None, data=None, insecure=False, timeout=TIMEOUT):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers or {},
                                 method="POST" if body is not None else "GET")
    ctx = ssl._create_unverified_context() if insecure else None
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:200]
        ra = e.headers.get("Retry-After") if e.headers else None
        raise HTTPStatusError(e.code, f"HTTP {e.code} from {url.split('?')[0]}: {detail}",
                              int(ra) if ra and ra.isdigit() else None) from None


def parse_time(v):
    """Accept epoch s / epoch ms / ISO-8601 / numeric string -> aware datetime."""
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return datetime.fromtimestamp(v / 1000 if v > 1e12 else v, tz=timezone.utc)
    if isinstance(v, str):
        if v.isdigit():
            return parse_time(int(v))
        try:
            dt = datetime.fromisoformat(v.replace("Z", "+00:00"))
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        except ValueError:
            return None
    return None


def until(dt):
    if not dt:
        return ""
    s = int((dt - datetime.now(timezone.utc)).total_seconds())
    if s <= 0:
        return "now"
    d, s = divmod(s, 86400)
    h, s = divmod(s, 3600)
    return f"{d}d {h}h" if d else f"{h}h {s // 60:02d}m"


def window_label(mins, default):
    if not mins:
        return default
    return {300: "5-hour", 10080: "weekly", 1440: "daily"}.get(int(mins), f"{int(mins)}-min")


def row(provider, window, pct=None, resets=None, detail=""):
    dt = parse_time(resets)
    return {"provider": provider, "window": window,
            "remaining_pct": None if pct is None else max(0.0, min(100.0, float(pct))),
            "resets_at": dt.isoformat() if dt else None,
            "resets_in": until(dt), "detail": detail}


def run(cmd, timeout=10, cwd=None, stdin=None):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                          errors="replace", cwd=cwd, input=stdin).stdout


def win_ps(script, timeout=20):
    """Run a Windows PowerShell script (from Windows or WSL); quoting-proof via -EncodedCommand."""
    if not WIN_PS:
        return ""
    import base64
    enc = base64.b64encode(script.encode("utf-16-le")).decode()
    return run([WIN_PS, "-NoProfile", "-NonInteractive", "-EncodedCommand", enc],
               timeout=timeout, cwd=WIN_CWD)


# ---------------------------------------------------------------- Claude Code
def claude_token():
    cfg = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    cred = cfg / ".credentials.json"
    blob = None
    if cred.exists():
        blob = json.loads(cred.read_text(encoding="utf-8"))
    elif IS_MAC:  # macOS stores it in the Keychain
        out = run(["security", "find-generic-password", "-s", "Claude Code-credentials", "-w"])
        blob = json.loads(out) if out.strip() else None
    if not blob:
        raise RuntimeError(f"no credentials at {cred} - log in with `claude` first")
    oauth = blob.get("claudeAiOauth") or {}
    if not oauth.get("accessToken"):
        raise RuntimeError("credentials file has no claudeAiOauth.accessToken (API-key login?)")
    exp = oauth.get("expiresAt")
    if exp and exp / 1000 < time.time():
        raise RuntimeError("OAuth token expired - run `claude` once to refresh it")
    return oauth["accessToken"]


def claude():
    d = http_json("https://api.anthropic.com/api/oauth/usage", {
        "Authorization": f"Bearer {claude_token()}",
        "anthropic-beta": "oauth-2025-04-20",
        "User-Agent": "claude-code/2.1",
        "Accept": "application/json",
    })
    rows = []
    for key, label in (("five_hour", "5-hour"), ("seven_day", "weekly (all)"),
                       ("seven_day_opus", "weekly Opus"), ("seven_day_sonnet", "weekly Sonnet")):
        p = d.get(key)
        if isinstance(p, dict) and p.get("utilization") is not None:
            rows.append(row("Claude", label, 100 - p["utilization"], p.get("resets_at")))
    ex = d.get("extra_usage")
    if isinstance(ex, dict) and ex.get("is_enabled"):
        used, lim = ex.get("used_credits"), ex.get("monthly_limit")
        rows.append(row("Claude", "extra usage",
                        None if ex.get("utilization") is None else 100 - ex["utilization"],
                        detail=f"{used} / {lim}" if lim else ""))
    if not rows:
        raise RuntimeError("no five_hour/seven_day data in response (not a Pro/Max login?)")
    return rows, d


# ---------------------------------------------------------------- Codex
def codex():
    exe = os.environ.get("CODEX_BIN") or shutil.which("codex")
    if not exe:
        raise RuntimeError("`codex` not on PATH (or set CODEX_BIN)")
    p = subprocess.Popen([exe, "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
                         errors="replace", bufsize=1)
    q = queue.Queue()
    threading.Thread(target=lambda: [q.put(l) for l in p.stdout], daemon=True).start()

    def send(msg):
        p.stdin.write(json.dumps(msg) + "\n")
        p.stdin.flush()

    def wait(msg_id, secs=20):
        end = time.time() + secs
        while time.time() < end:
            try:
                line = q.get(timeout=max(0.05, end - time.time()))
            except queue.Empty:
                break
            try:
                m = json.loads(line)
            except ValueError:
                continue
            if m.get("id") == msg_id:
                if "error" in m:
                    raise RuntimeError(f"app-server: {m['error'].get('message', m['error'])}")
                return m.get("result") or {}
        raise RuntimeError("timed out waiting for `codex app-server`")

    try:
        send({"method": "initialize", "id": 0,
              "params": {"clientInfo": {"name": "quota_py", "title": "quota.py", "version": "0.1"}}})
        wait(0)
        send({"method": "initialized"})
        send({"method": "account/rateLimits/read", "id": 1})
        res = wait(1)
    finally:
        p.kill()

    rows = []

    def add(snapshot, prefix=""):
        for key, default in (("primary", "5-hour"), ("secondary", "weekly")):
            w = (snapshot or {}).get(key)
            if w and w.get("usedPercent") is not None:
                rows.append(row("Codex", prefix + window_label(w.get("windowDurationMins"), default),
                                100 - w["usedPercent"], w.get("resetsAt")))

    add(res.get("rateLimits"))
    # extra buckets (e.g. per-model limits), if this Codex version reports them
    for lim_id, snap in (res.get("rateLimitsByLimitId") or {}).items():
        if snap and snap != res.get("rateLimits"):
            add(snap, prefix=f"{snap.get('limitName') or lim_id}: ")
    if not rows:
        raise RuntimeError("no rate-limit windows returned (logged in with ChatGPT? `codex login`)")
    return rows, res


# ---------------------------------------------------------------- Antigravity
def ag_processes():
    """Return [(pid, cmdline, on_windows)] for Antigravity language_server processes.

    From WSL, Antigravity normally runs on the Windows side, so look there too."""
    procs = []
    if IS_WIN or IS_WSL:
        out = win_ps("Get-CimInstance Win32_Process -Filter \"Name like 'language_server%'\" | "
                     "Select-Object ProcessId,CommandLine | ConvertTo-Json -Compress").strip()
        if out:
            try:
                data = json.loads(out)
                for d in data if isinstance(data, list) else [data]:
                    procs.append((int(d["ProcessId"]), d.get("CommandLine") or "", True))
            except (ValueError, KeyError, TypeError):
                pass
    if not IS_WIN:
        for line in run(["ps", "-axo", "pid=,command="]).splitlines():
            if "language_server" in line:
                pid, _, cmd = line.strip().partition(" ")
                procs.append((int(pid), cmd, False))
    return [p for p in procs if "antigravity" in p[1].lower() and "--csrf_token" in p[1]]


def listening_ports(pid, on_windows):
    ports = set()
    try:
        if on_windows:
            out = win_ps(f"Get-NetTCPConnection -OwningProcess {pid} -State Listen | "
                         "Select-Object -ExpandProperty LocalPort")
            ports |= {int(x) for x in out.split() if x.isdigit()}
        elif IS_MAC:
            out = run(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN", "-a", "-p", str(pid)])
            ports |= {int(m) for m in re.findall(r":(\d+) \(LISTEN\)", out)}
        else:
            out = run(["ss", "-ltnpH"])
            for line in out.splitlines():
                if f"pid={pid}," in line:
                    m = re.search(r":(\d+)\s", line)
                    if m:
                        ports.add(int(m.group(1)))
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ports


def ag_post(url, headers, body, via_windows):
    """POST to the local language server. From WSL the server is on Windows' loopback,
    which WSL2 (NAT mode) can't reach, so send the request with Windows' curl.exe."""
    if not via_windows:
        return http_json(url, headers, body, insecure=True, timeout=3)
    if not WIN_CURL:
        raise RuntimeError("curl.exe not found (needed to reach Windows localhost from WSL)")
    cmd = [WIN_CURL, "-sk", "--max-time", "3", "-X", "POST"]  # no --fail: keep the JSON error body
    for k, v in headers.items():
        cmd += ["-H", f"{k}: {v}"]
    out = run(cmd + ["--data-binary", "@-", url], timeout=10, cwd=WIN_CWD,
              stdin=json.dumps(body))
    if not out.strip():
        raise RuntimeError("no response")
    try:
        return json.loads(out)
    except ValueError:
        raise RuntimeError(f"non-JSON reply: {out.strip()[:60]}") from None


def ag_pools(resp):
    """Walk the response for model entries carrying quotaInfo; group identical pools."""
    models = []

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("quotaInfo"), dict):
                qi = o["quotaInfo"]
                # proto3 JSON omits zero values, so a missing fraction means 0 left
                frac = qi.get("remainingFraction", 0.0)
                label = o.get("label") or o.get("displayName") or o.get("modelName") or "model"
                models.append((label, float(frac), qi.get("resetTime")))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(resp)
    pools = {}
    for label, frac, reset in models:
        pools.setdefault((round(frac, 4), reset), []).append(label)
    return [(labels, frac, reset) for (frac, reset), labels in pools.items()]


def ag_body():
    return {"metadata": {"ideName": "antigravity", "extensionName": "antigravity", "locale": "en"}}


def ag_hub_records():
    """Records the Antigravity app writes for its language server, newest first:
    <home>/.gemini/antigravity/daemon/hub_<httpPort>.json = {pid, httpsPort, httpPort,
    csrfToken, lsVersion}. Returns [(record, on_windows)].

    Current builds start language_server without --csrf_token, so this file is where the
    port and token are published. From WSL the app is on the Windows side."""
    homes = [(Path.home(), IS_WIN)]
    try:
        if IS_WSL:  # %USERPROFILE% (C:\Users\<name>) as /mnt/c/Users/<name>
            prof = win_ps("$env:USERPROFILE").strip()
            wp = run(["wslpath", "-u", prof]).strip() if prof else ""
            if wp:
                homes.append((Path(wp), True))
    except (OSError, subprocess.TimeoutExpired):
        pass
    found = []
    for home, on_win in homes:
        d = home / ".gemini" / "antigravity" / "daemon"
        if not d.is_dir():
            continue
        for f in d.glob("hub_*.json"):
            try:
                rec = json.loads(f.read_text(encoding="utf-8"))
                mtime = f.stat().st_mtime
            except (OSError, ValueError):
                continue
            if isinstance(rec, dict) and rec.get("csrfToken"):
                found.append((mtime, rec, on_win))
    found.sort(key=lambda x: x[0], reverse=True)
    return [(rec, on_win) for _, rec, on_win in found]


def ag_try(csrf, ports, on_win, errors):
    """POST GetUserStatus to each (scheme, port) until one answers with quota pools."""
    hdr = {"Content-Type": "application/json", "Connect-Protocol-Version": "1",
           "X-Codeium-Csrf-Token": csrf.strip('"')}
    for scheme, port in ports:
        url = (f"{scheme}://127.0.0.1:{port}/exa.language_server_pb."
               "LanguageServerService/GetUserStatus")
        try:
            resp = ag_post(url, hdr, ag_body(), on_win and not IS_WIN)
        except Exception as e:  # wrong port/scheme or stale record - keep probing
            errors.append(f"{port}/{scheme}: {e}")
            continue
        if ag_pools(resp):
            return resp
        msg = resp.get("message") if isinstance(resp, dict) else None  # e.g. invalid CSRF token
        errors.append(f"{port}/{scheme}: {msg or 'response had no quotaInfo'}")
    return None


def ag_rows(resp):
    rows = []
    for labels, frac, reset in sorted(ag_pools(resp), key=lambda p: p[1]):
        # "Claude Opus 5.5 (Low|Medium|High)" -> "Claude Opus 5.5"
        bases = list(dict.fromkeys(re.sub(r"\s*\([^)]*\)$", "", l) for l in labels))
        name = ", ".join(bases)
        if len(name) > 50:
            name = name[:47].rstrip(", ") + "..."
        rows.append(row("Antigravity", name, frac * 100, reset,
                        detail=f"{len(labels)} models" if len(labels) > 1 else ""))
    return rows


def antigravity():
    errors = []
    hubs = ag_hub_records()
    for rec, on_win in hubs:
        ports = [("https", rec.get("httpsPort")), ("http", rec.get("httpPort"))]
        resp = ag_try(rec["csrfToken"], [(s, p) for s, p in ports if p], on_win, errors)
        if resp is not None:
            return ag_rows(resp), resp
    # older builds: language_server started with --csrf_token on its command line
    procs = ag_processes()
    if not hubs and not procs:
        raise RuntimeError("Antigravity language server not running - open Antigravity first")
    for pid, cmd, on_win in procs:
        csrf = re.search(r"--csrf_token[= ](\S+)", cmd)
        ext = re.search(r"--extension_server_port[= ](\d+)", cmd)
        if not csrf:
            continue
        cand = []
        if ext:
            cand += [int(ext.group(1)) + 1, int(ext.group(1))]
        cand += sorted(listening_ports(pid, on_win) - set(cand))
        resp = ag_try(csrf.group(1), [(s, p) for p in cand for s in ("https", "http")],
                      on_win, errors)
        if resp is not None:
            return ag_rows(resp), resp
    raise RuntimeError("could not query language server - is Antigravity running? tried: "
                       + "; ".join(errors[:4]))


# ---------------------------------------------------------------- OpenRouter
def openrouter():
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("set OPENROUTER_API_KEY")
    d = http_json("https://openrouter.ai/api/v1/key", {"Authorization": f"Bearer {key}"})
    data = d.get("data", d)
    rows = []

    free = None  # find the free-model daily counter wherever it lives

    def walk(o, path=""):
        nonlocal free
        if isinstance(o, dict):
            if {"limit", "remaining", "used"} <= o.keys() and "free" in path.lower():
                free = o
            for k, v in o.items():
                walk(v, f"{path}.{k}")

    walk(data)
    midnight = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    next_midnight = midnight.timestamp() + 86400
    if free and free.get("limit"):
        rows.append(row("OpenRouter", ":free reqs/day", 100 * free["remaining"] / free["limit"],
                        next_midnight, detail=f"{free['remaining']}/{free['limit']} left"))
    else:
        rows.append(row("OpenRouter", ":free reqs/day", None, next_midnight,
                        detail="counter not in /key response; cap is 50/day "
                               "(<10 credits bought) or 1000/day"))
    if data.get("limit") is not None and data.get("limit_remaining") is not None:
        lim = data["limit"]
        rows.append(row("OpenRouter", f"key credit cap ({data.get('limit_reset') or 'no reset'})",
                        100 * data["limit_remaining"] / lim if lim else None,
                        detail=f"${data['limit_remaining']:.2f} of ${lim:.2f} left"))
    if data.get("usage") is not None:
        rows.append(row("OpenRouter", "credits used (key)", None,
                        detail=f"${data['usage']:.4f}"))
    return rows, d


# ---------------------------------------------------------------- OpenCode Go
def opencode_auth_files():
    """Candidate paths of the opencode CLI's auth.json, most likely first."""
    home = Path.home()
    c = []
    if os.environ.get("XDG_DATA_HOME"):
        c.append(Path(os.environ["XDG_DATA_HOME"]) / "opencode" / "auth.json")
    c.append(home / ".local" / "share" / "opencode" / "auth.json")  # Linux/WSL + Windows
    if IS_MAC:
        c.append(home / "Library" / "Application Support" / "opencode" / "auth.json")
    for var in ("LOCALAPPDATA", "APPDATA"):
        if IS_WIN and os.environ.get(var):
            c.append(Path(os.environ[var]) / "opencode" / "auth.json")
    if IS_WSL:  # opencode may be installed on the Windows side only
        prof = win_ps("$env:USERPROFILE").strip()
        if prof:
            wp = run(["wslpath", "-u", prof]).strip()
            if wp:
                c.append(Path(wp) / ".local" / "share" / "opencode" / "auth.json")
    return c


def opencode_key():
    """OPENCODE_API_KEY, else the key the opencode CLI stored via /connect (auth.json)."""
    if os.environ.get("OPENCODE_API_KEY"):
        return os.environ["OPENCODE_API_KEY"], "$OPENCODE_API_KEY"
    for f in opencode_auth_files():
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for pid in ("opencode-go", "opencode"):  # Go key first; Zen key is same workspace
            e = data.get(pid)
            if isinstance(e, dict) and e.get("type", "api") == "api":
                k = e.get("key") or e.get("apiKey")
                if k:
                    return k, f"{f} [{pid}]"
    return None, None


def opencode_go():
    key, src = opencode_key()
    if not key:
        raise RuntimeError("no key: set OPENCODE_API_KEY or run `opencode` and /connect "
                           "OpenCode Go (looked in " + ", ".join(map(str, opencode_auth_files())) + ")")
    try:
        d = http_json("https://opencode.ai/zen/go/v1/usage",
                      {"Authorization": f"Bearer {key}", "Accept": "application/json",
                       "User-Agent": "quota.py"})
    except HTTPStatusError as e:
        if e.code in (401, 403):
            raise RuntimeError(f"HTTP {e.code}: key from {src} rejected "
                               "(is it from the workspace with the Go subscription?)") from None
        raise
    usage = d.get("usage") or {}
    rows = []
    for key_, label in (("rolling", "5-hour"), ("weekly", "weekly"), ("monthly", "monthly")):
        w = usage.get(key_)
        if isinstance(w, dict) and w.get("percent") is not None:
            status = w.get("status") or "ok"
            rows.append(row("OpenCode Go", label, 100 - float(w["percent"]), w.get("resetsAt"),
                            detail="" if status == "ok" else f"status: {status}"))
    if not rows:
        raise RuntimeError("unexpected response (no usage windows) - is Go subscribed? "
                           "try --raw")
    return rows, d


# ---------------------------------------------------------------- OpenCode Zen
def zen():
    return [row("OpenCode Zen", "free models", None,
                detail="no quota endpoint; only signal is HTTP 429 FreeUsageLimitError")], {}


DISPLAY = {"claude": "Claude", "codex": "Codex", "antigravity": "Antigravity",
           "openrouter": "OpenRouter", "go": "OpenCode Go", "zen": "OpenCode Zen"}
PROVIDERS = {"claude": claude, "codex": codex, "antigravity": antigravity,
             "openrouter": openrouter, "go": opencode_go, "zen": zen}


# ---------------------------------------------------------------- output
def color(pct, text, on):
    if not on or pct is None:
        return text
    c = "32" if pct > 50 else "33" if pct > 20 else "31"
    return f"\033[{c}m{text}\033[0m"


def bar(pct, width=10):
    if pct is None:
        return " " * width
    n = round(pct / 100 * width)
    return "█" * n + "░" * (width - n)


def print_table(rows, use_color):
    hdr = ("Provider", "Window", "Left", "", "Resets in", "Detail")
    cells = [(r["provider"], r["window"],
              "" if r["remaining_pct"] is None else f"{r['remaining_pct']:.0f}%",
              bar(r["remaining_pct"]), r["resets_in"], r["detail"]) for r in rows]
    widths = [max(len(str(c[i])) for c in cells + [hdr]) for i in range(len(hdr))]
    line = lambda c: "  ".join(str(x).ljust(widths[i]) for i, x in enumerate(c)).rstrip()
    print(line(hdr))
    print("  ".join("-" * w for w in widths))
    last = None
    for r, c in zip(rows, cells):
        if last and r["provider"] != last:
            print()
        last = r["provider"]
        txt = line(c)
        if r["remaining_pct"] is not None:  # colour the % + bar
            start = sum(widths[:2]) + 4
            seg = txt[start:start + widths[2] + 2 + widths[3]]
            txt = txt[:start] + color(r["remaining_pct"], seg, use_color) + txt[start + len(seg):]
        print(txt)


def short_name(r):
    """Compact label: provider + abbreviated window, e.g. 'Claude 5h', 'Codex wk'."""
    w = r["window"]
    if r["provider"] == "Antigravity":
        bases = [b.strip() for b in w.rstrip(".").split(",") if b.strip()]
        w = bases[0] if len(bases) == 1 else "/".join(dict.fromkeys(b.split()[0] for b in bases))
        return f"AG {w}"
    for long, short in (("weekly (all)", "wk"), ("weekly", "wk"), ("5-hour", "5h"),
                        ("monthly", "mo"), ("daily", "day"), (":free reqs/day", "free/day")):
        w = w.replace(long, short)
    w = re.sub(r"key credit cap.*", "key cap", w)
    return f"{r['provider']} {w}"


def print_compact(rows, use_color):
    shown, stale = [], False
    for r in rows:
        pct = r["remaining_pct"]
        if r["window"] == "ERROR":
            left = "ERR"
        elif pct is None:
            continue  # info-only rows (Zen, credits used) don't fit compact mode
        else:
            left = f"{pct:.0f}%"
        mark = "*" if "cached" in (r.get("detail") or "") else ""
        stale = stale or bool(mark)
        shown.append((short_name(r) if r["window"] != "ERROR" else r["provider"], left,
                      r["resets_in"], pct, mark))
    hdr = ("Provider", "Left", "Resets in")
    w0 = max(len(x[0]) for x in shown + [hdr])
    w1 = max(len(x[1]) for x in shown + [hdr])
    print(f"{hdr[0]:<{w0}}  {hdr[1]:>{w1}}  {hdr[2]}")
    for name, left, resets, pct, mark in shown:
        cell = f"{left:>{w1}}"
        if left == "ERR":
            cell = f"\033[31m{cell}\033[0m" if use_color else cell
        else:
            cell = color(pct, cell, use_color)
        print(f"{name:<{w0}}  {cell}{mark or ' '} {resets}".rstrip())
    if stale:
        print("* last good snapshot (vendor error / rate limit); run without --compact for details")


# ---------------------------------------------------------------- cache
# Vendor usage endpoints are themselves rate-limited (Claude's especially), so results
# are cached on disk and reused until they are older than the provider's TTL. On an
# error the last good snapshot is shown instead, and a 429 triggers a back-off.
DEFAULT_TTL = {"claude": 180, "codex": 60, "antigravity": 30, "openrouter": 120, "go": 60,
               "zen": 0}
DEFAULT_BACKOFF = 300  # seconds to stay away after a 429 without Retry-After


def cache_dir():
    base = os.environ.get("LOCALAPPDATA") if IS_WIN else None
    base = base or os.environ.get("XDG_CACHE_HOME") or str(Path.home() / ".cache")
    d = Path(base) / "quota-py"
    d.mkdir(parents=True, exist_ok=True)
    return d


def cache_load(name):
    try:
        return json.loads((cache_dir() / f"{name}.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def cache_save(name, entry):
    try:
        f = cache_dir() / f"{name}.json"
        tmp = f.with_suffix(".tmp")
        tmp.write_text(json.dumps(entry, default=str), encoding="utf-8")
        os.replace(tmp, f)
    except OSError:
        pass


def ago(secs):
    secs = int(secs + 0.999)  # round up so a fresh 300 s back-off reads "5m"
    return f"{secs}s" if secs < 60 else f"{secs // 60}m" if secs < 3600 else f"{secs // 3600}h{secs % 3600 // 60:02d}m"


def refresh_rows(rows, age=None, note=None):
    """Recompute countdowns for cached rows; flag stale ones."""
    out = []
    for r in rows:
        r = dict(r)
        dt = parse_time(r.get("resets_at"))
        r["resets_in"] = until(dt)
        tags = []
        if dt and dt <= datetime.now(timezone.utc):
            tags.append("window has reset since snapshot")
        if note:
            tags.append(note)
        if tags:
            r["detail"] = "; ".join(filter(None, [r.get("detail")] + tags))
        if age is not None:
            r["age_s"] = int(age)
        out.append(r)
    return out


def fetch(name, max_age=None, fresh=False):
    """Return (rows, raw, error) for one provider, going through the cache."""
    now = time.time()
    ttl = DEFAULT_TTL.get(name, 60) if max_age is None else max_age
    c = cache_load(name)
    age = now - c["ts"] if c.get("ts") else None
    if not fresh and c.get("rows") and age is not None and age < ttl:
        return refresh_rows(c["rows"], age), c.get("raw"), None
    backoff = c.get("backoff_until", 0)
    if backoff > now:
        wait = f"rate-limited by vendor, retrying in {ago(backoff - now)}"
        if c.get("rows"):
            return refresh_rows(c["rows"], age, f"cached {ago(age)} ago ({wait})"), c.get("raw"), None
        return [], None, wait
    try:
        rows, raw = PROVIDERS[name]()
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
        if isinstance(e, HTTPStatusError) and e.code == 429:
            c["backoff_until"] = now + (e.retry_after or DEFAULT_BACKOFF)
            cache_save(name, c)
            err = f"rate-limited by vendor (HTTP 429), retrying in {ago(c['backoff_until'] - now)}"
        if c.get("rows"):  # fall back to last good snapshot
            return refresh_rows(c["rows"], age, f"cached {ago(age)} ago; {err}"), c.get("raw"), None
        return [], None, err
    if DEFAULT_TTL.get(name, 60) > 0:
        cache_save(name, {"ts": now, "rows": rows, "raw": raw})
    return refresh_rows(rows, 0), raw, None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("-p", "--providers", default=",".join(PROVIDERS),
                    help=f"comma list from: {','.join(PROVIDERS)}")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    ap.add_argument("--raw", action="store_true", help="include raw provider responses")
    ap.add_argument("--no-color", action="store_true")
    ap.add_argument("-c", "--compact", action="store_true",
                    help="short table: provider/window, %% left, reset countdown")
    ap.add_argument("--max-age", type=int, metavar="SECS",
                    help="reuse cached results younger than this (default per provider: "
                         + ", ".join(f"{k} {v}s" for k, v in DEFAULT_TTL.items() if v) + ")")
    ap.add_argument("--fresh", action="store_true",
                    help="ignore the cache and query now (still honours a 429 back-off)")
    a = ap.parse_args()

    names = [n.strip().lower() for n in a.providers.split(",") if n.strip()]
    bad = [n for n in names if n not in PROVIDERS]
    if bad:
        ap.error(f"unknown provider(s): {', '.join(bad)}")

    def call(n):
        return (n,) + fetch(n, a.max_age, a.fresh)

    with ThreadPoolExecutor(len(names)) as ex:
        results = list(ex.map(call, names))

    rows, raws, errs = [], {}, {}
    for n, r, raw, err in results:
        rows += r
        if raw is not None:
            raws[n] = raw
        if err:
            errs[n] = err
            rows.append(row(DISPLAY.get(n, n), "ERROR", None, detail=err))

    if a.json:
        out = {"collected_at": datetime.now(timezone.utc).isoformat(), "rows": rows, "errors": errs}
        if a.raw:
            out["raw"] = raws
        print(json.dumps(out, indent=2, default=str))
        return

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if IS_WIN:
        os.system("")  # enable ANSI escapes on legacy consoles
    use_color = sys.stdout.isatty() and not a.no_color and "NO_COLOR" not in os.environ
    (print_compact if a.compact else print_table)(rows, use_color)
    if a.raw:
        print("\n# raw responses\n" + json.dumps(raws, indent=2, default=str))


if __name__ == "__main__":
    main()
