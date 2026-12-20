#!/usr/bin/env python3
"""Isolated verification probes for an upgraded OpenCode 2.4.x installation.

Uses disposable XDG_* directories and --standalone so it never touches your
live ~/.config/opencode or ~/.local/share/opencode state.
Pass --live to also run a short LLM check (copies ~/.local/share/opencode/auth.json
into the temporary profile).
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run_oc(args: list[str], *, env: dict[str, str], cwd: Path, timeout: int = 45) -> tuple[int, str, str]:
    r = subprocess.run(
        ["opencode", *args],
        env=env,
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return r.returncode, r.stdout, r.stderr


def make_iso_env(base: Path, *, copy_auth: bool) -> dict[str, str]:
    for sub in ("config/opencode", "data/opencode", "state/opencode", "cache/opencode"):
        (base / sub).mkdir(parents=True, exist_ok=True)
    auth_src = Path.home() / ".local/share/opencode/auth.json"
    if copy_auth and auth_src.is_file():
        shutil.copy2(auth_src, base / "data/opencode/auth.json")
    env = {k: v for k, v in os.environ.items() if not k.startswith("OPENCODE_")}
    env.update(
        {
            "XDG_CONFIG_HOME": str(base / "config"),
            "XDG_DATA_HOME": str(base / "data"),
            "XDG_STATE_HOME": str(base / "state"),
            "XDG_CACHE_HOME": str(base / "cache"),
            "OPENCODE_DISABLE_PROJECT_CONFIG": "1",
            "OPENCODE_DISABLE_CLAUDE_CODE": "1",
        }
    )
    return env


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--live", action="store_true", help="Also run a live model probe (requires auth.json)")
    parser.add_argument("--model", default="opencode-go/glm-5.3-flash", help="Model for --live probe")
    args = parser.parse_args()

    # 1. Version check
    r_ver = subprocess.run(["opencode", "--version"], capture_output=True, text=True, check=True)
    ver_out = r_ver.stdout.strip()
    print(f"[PASS] opencode --version: {ver_out}")
    if "v2." not in ver_out and not ver_out.startswith("2."):
        print(f"[FAIL] Expected OpenCode 2.x version, got: {ver_out!r}", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory(prefix="verify-opencode-v2-") as td_str:
        td = Path(td_str)
        work = td / "work"
        work.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=work, check=True)
        (work / "hello.txt").write_text("HELLO_VERIFY\n", encoding="utf-8")

        env = make_iso_env(td / "iso", copy_auth=args.live)
        env["PWD"] = str(work)

        # 2. debug config --standalone returns a JSON array & preserves codemode: false
        cfg_env = dict(env)
        cfg_env["OPENCODE_CONFIG_CONTENT"] = json.dumps(
            {
                "mcp": {
                    "servers": {
                        "robomate": {
                            "type": "local",
                            "command": ["false"],
                            "disabled": True,
                            "codemode": False,
                            "timeout": {"startup": 1900000, "catalog": 1900000, "execution": 1900000},
                        }
                    }
                }
            }
        )
        rc, out, err = run_oc(["debug", "config", "--standalone"], env=cfg_env, cwd=work)
        assert rc == 0, f"debug config failed: {err}"
        docs = json.loads(out)
        assert isinstance(docs, list) and docs, f"Expected list from 2.x debug config, got: {type(docs)}"
        srv = docs[-1]["info"]["mcp"]["servers"]["robomate"]
        assert srv["disabled"] is True and srv["codemode"] is False, f"Unexpected server shape: {srv}"
        print("[PASS] debug config --standalone: JSON array, disabled=True, codemode=False preserved")

        # 3. debug agents --standalone returns resolved build agent permissions
        rc, out, err = run_oc(["debug", "agents", "--standalone"], env=env, cwd=work)
        assert rc == 0, f"debug agents failed: {err}"
        agents = json.loads(out)
        build = next(a for a in agents if a.get("id") == "build")
        assert isinstance(build.get("permissions"), list) and build["permissions"]
        print(f"[PASS] debug agents --standalone: build has {len(build['permissions'])} permission rules")

        if not args.live:
            print("All non-LLM OpenCode 2.x checks passed. Re-run with --live to test model session + ask auto-reject.")
            return 0

        # 4. Live session ID capture + --session resume
        rc, out, err = run_oc(
            [
                "run", "--standalone", "--model", args.model, "--format", "json",
                "Reply with OK only. Do not call any tools.",
            ],
            env=env,
            cwd=work,
            timeout=60,
        )
        assert rc == 0, f"live run failed: {err}"
        ses_id = next((json.loads(l).get("sessionID") for l in out.splitlines() if "sessionID" in l), None)
        assert isinstance(ses_id, str) and ses_id.startswith("ses_"), f"No ses_ ID captured: {out[:300]}"
        print(f"[PASS] live run --standalone --format json captured sessionID={ses_id}")

        rc2, out2, err2 = run_oc(
            ["run", "--standalone", "--model", args.model, "--session", ses_id, "--format", "json", "Reply YES only."],
            env=env,
            cwd=work,
            timeout=60,
        )
        assert rc2 == 0, f"live resume failed: {err2}"
        print(f"[PASS] live --session {ses_id} resume succeeded")

        # 5. Live headless ask without --auto auto-rejects instead of hanging
        ask_env = dict(env)
        ask_env["OPENCODE_CONFIG_CONTENT"] = json.dumps(
            {
                "agents": {
                    "probe_ask": {
                        "mode": "primary",
                        "permissions": [{"action": "read", "resource": "*", "effect": "ask"}],
                    }
                }
            }
        )
        rc3, out3, err3 = run_oc(
            [
                "run", "--standalone", "--agent", "probe_ask", "--model", args.model, "--format", "json",
                f"Use the read tool on `{work / 'hello.txt'}`.",
            ],
            env=ask_env,
            cwd=work,
            timeout=45,
        )
        assert rc3 == 0 and "HELLO_VERIFY" not in out3, f"ask probe failed: rc={rc3} err={err3}"
        print("[PASS] live headless ask without --auto auto-rejected without hanging")

    return 0


if __name__ == "__main__":
    sys.exit(main())
