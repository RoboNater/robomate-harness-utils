# Antigravity quota investigation: app 2.35.1 and agy CLI 1.5.17

Date: 2026-11-25. Times are local (EST) unless marked Z.

## Summary

`python3 quota.py -p antigravity` could not read live quota. It showed a cached snapshot from 2026-11-02 instead. The servers were not at fault: both language servers were running and answering requests.

- The Windows Antigravity app (version 2.35.1) starts its language server without `--csrf_token`. `quota.py` only accepted servers that had that flag, so it reported "not running".
- The app publishes the port and CSRF token in `daemon\hub_<httpPort>.json`. `quota.py` did not read that file.
- The WSL `agy` CLI runs its language server inside the `agy` process and publishes no token that `quota.py` can read.
- When a live query fails, `quota.py` falls back to the cached snapshot, including the cached `--raw` response.

Nothing needs to be started in `agy` or the Windows app.

`quota.py` now reads the Windows app's hub record, queries `GetUserStatus`, and returns the current 27 models. Those numbers come from the Windows app's server, which is signed in to the same account as the WSL `agy`.

## Environment

| Item | Value |
|---|---|
| WSL | kernel `6.18.58.1-microsoft-standard-WSL2`, user `user2` |
| Windows user | `system1\user1` |
| Antigravity app | `Antigravity.exe` product version 2.35.1.0 |
| Windows language server | `language_server.exe`, PID 4408, started 10:23:43; `lsVersion` 2.35.1 |
| WSL agy CLI | `/home/user2/.local/bin/agy`, version 1.5.17; PID 561539, ran 12:13:38 to 12:57:46 |
| Windows agy CLI | `C:\Users\user1\AppData\Local\agy\bin\agy.exe`, PID 54940, started 12:15:19; still running at 13:00 |

`docs/` did not exist in the repo before this file. `docs/development/` was created for it.

## Symptoms

Output of `quota.py` before the fix (cached rows, live query failed):

```
Antigravity  Gemini 3.8 Flash, Claude Opus 5.5, Claude Sonne...  100%  ...  cached 563h19m ago; RuntimeError: Antigravity language server not running - open Antigravity first
Antigravity  Gemini 4 Argon                                      100%  ...  cached 563h19m ago; RuntimeError: ...
```

The cache file `~/.cache/quota-py/antigravity.json` was written 2026-11-02 00:59. It has 13 models in two pools. The truncated labels hide some names. The current `agy models` list has 27 models.

## Root cause

1. **Discovery filter.** `ag_processes()` (`quota.py:250`) only accepted processes whose command line contains `--csrf_token`. The Windows language server (PID 4408) does not have that flag:

   ```
   language_server.exe --standalone --override_ide_name antigravity --subclient_type hub --override_ide_version 2.35.1 --override_user_agent_name antigravity --https_server_port 0 --app_data_dir antigravity --api_server_url https://generativelanguage.googleapis.com --cloud_code_endpoint https://daily-cloudcode-pa.googleapis.com --enable_sidecars --host_bridge_url=http://127.0.0.1:37449 --read_host_bridge_token_from_stdin
   ```

   The scan returned `[]` while the server was answering requests.

2. **In-process CLI server.** The WSL `agy` log says `Starting language server process with pid 561539`. There is no separate `language_server` process for the Linux `ps` scan to find, and no token file.

3. **Silent cache fallback.** `fetch()` returns the last good rows and the cached raw response when a live query fails. That is why both the table and `--raw` looked old.

4. **Leftover debugger call.** A `breakpoint()` in the success path (line 368 before the fix) would have paused the run in pdb as soon as a server was found.

## CSRF token: Windows app versus WSL agy

All three servers below require a CSRF token on `GetUserStatus`. A request with no token gets `401 unauthenticated: missing CSRF token`. The two servers I tested with a wrong value return `401 unauthenticated: invalid CSRF token`. Both accept the header name `X-Codeium-Csrf-Token`.

| | Windows app `language_server.exe` (PID 4408) | WSL `agy` (PID 561539, exited 12:57:46) | Windows `agy.exe` (PID 54940) |
|---|---|---|---|
| Ports | HTTPS 37451, HTTP 37452 | HTTPS 46501, HTTP 45233 | HTTPS 42436, HTTP 42437 |
| Token on command line | No | No (`agy`, no arguments) | No (`agy.exe`, no arguments) |
| Child processes | None found | None found | `uv.exe` (PID 54820) |
| Discovery file with token | Yes: `daemon\hub_37452.json` | No | No `hub_*.json` for PID 54940 |
| Token readable by a same-user process | Yes (the file) | Not found | Not found |
| Live token check | Passed | Could not test after exit | Not tested with a token |

### Windows app: token available

File: `C:\Users\user1\.gemini\antigravity\daemon\hub_37452.json`. From WSL: `/mnt/c/Users/user1/.gemini/antigravity/daemon/hub_37452.json`.

Keys (values are not reproduced here):

- `pid`: 4408, matching the running `language_server.exe`
- `httpsPort`: 37451
- `httpPort`: 37452 (the file name is `hub_<httpPort>.json`)
- `lsVersion`: `2.35.1`
- `csrfToken`: a 36-character UUID-format string

What I verified:

- The file was written at 10:23:44, one second after the server started at 10:23:43.
- `GetUserStatus` sent to `https://127.0.0.1:37451` with this token returns `userStatus` and the quota pools. The token is valid.
- Plain HTTP to 37451 returns `400 Client sent an HTTP request to an HTTPS server.` HTTPS to 37452 fails the TLS handshake. That confirms which port serves which protocol.
- From WSL the file is readable through drvfs. Its mode is `-rwxrwxrwx`.
- Five older records (`hub_30945`, `hub_18419`, `hub_54485`, `hub_36431`, `hub_39421`, dated Nov 14 to Nov 24) refer to PIDs 41056, 35268, 55580, 26404 and 424. None of those PIDs is running, so those records are stale. `quota.py` tries records newest first, so stale records are only probed when the newest one fails.

### WSL agy: token not available

I checked these while the process was running, between 12:13 and 12:57:

- **Command line and children.** The process is `agy` with no arguments and has no child processes.
- **Environment at exec time.** `/proc/561539/environ` contains no `ANTIGRAVITY_*` variables and no CSRF variables. I checked variable names only. This file shows the environment the process started with. It does not show values the process sets later.
- **Discovery files.** `~/.gemini/antigravity-cli/` has no `daemon` directory and no `hub_*.json`. `jetski_state.pbtxt` has no token field. Its keys are `post_onboarding`, `installation_uuid` and `migrations`. The directory also holds `antigravity-oauth-token`. I did not open it.
- **Logs.** The CLI log for this session (`log/cli-20261125_121338.log`) has no lines that mention `csrf`. It does record `Language server listening on random port at 46501 for HTTPS (gRPC)`, `... 45233 for HTTP`, and `Language server version: 1.5.17`.
- **Text search.** `grep -ril csrf` over `~/.gemini/antigravity-cli`, `~/.config/antigravity` and `~/.gemini/config` matches only builtin documentation files under `builtin/`.
- **CLI commands.** The `agy` subcommands are `acp`, `agent`/`agents`, `changelog`, `help`, `install`, `mcp`, `mic-serve`, `models`, `plugin`/`plugins`, `remote-control` and `update`. None is described as starting the language server or printing its token. `remote-control` manages a separate background daemon.

The product's own documentation says where the token goes. `~/.gemini/antigravity-cli/builtin/skills/conversations/SKILL.md` (lines 26 to 28) says:

> Shell commands the agent runs receive the server address in `ANTIGRAVITY_LS_ADDRESS` (`host:port`, no scheme) and a CSRF token in `ANTIGRAVITY_CSRF_TOKEN`.

Line 43 says "The server runs on this machine." The same strings appear in the `agy` binary and in the Windows `language_server.exe`. The Windows binary also contains `ResolveCsrfTokensFromEnv`.

My interpretation, not verified at runtime: the WSL agy keeps the token in memory and passes it to the commands it runs through `ANTIGRAVITY_CSRF_TOKEN`. A shell you start yourself, such as the one `quota.py` runs in, does not get it. I did not confirm this by running an agent command that prints its environment.

### Windows agy.exe

Its server enforces CSRF (no token returns 401). It has no discovery file. I did not find where its token is published, and I did not test it with a token. `quota.py` does not query this server.

### Token exposure check

I searched the Windows profile for the six hub-record token values, without printing them:

- Scope: 6,238 files under `.gemini\antigravity`, `AppData\Local\agy` and `AppData\Roaming\antigravity`. I excluded the hub files and any file over 60 MB.
- Result: one file contains token values, `AppData\Roaming\antigravity\Local Storage\leveldb\000003.log`. It has three occurrences, for PIDs 4408 (current), 26404 and 424 (both stopped).
- Transcripts, logs and the conversation database that mention "csrf" do not contain token values.

Impact: any process running as your Windows user can already read `hub_37452.json`, so this does not widen access. It does place copies of tokens for stopped servers in a second file. LevelDB log files may keep old values until they are compacted.

## Fix applied in quota.py

- `ag_hub_records()` (line 344) reads `daemon\hub_*.json` from the local home, and under WSL from the Windows profile (`$env:USERPROFILE` converted with `wslpath`). Newest first. Records without `csrfToken` are skipped.
- `antigravity()` (line 409) tries hub records first, using the HTTPS port and then the HTTP port. If neither answers, it falls back to the legacy `--csrf_token` process scan for older builds.
- `ag_try()` (line 377) sends `GetUserStatus`. Errors now carry the server's message, for example `invalid CSRF token`, instead of `no response`.
- `ag_post()`: removed `curl --fail` so the JSON error body reaches the caller. Non-JSON replies raise a clear error.
- `short_name()` (line 595): compact mode (`-c`) no longer crashes when a window name ends with a comma. The `IndexError` was already in the code and the new names triggered it.
- `ag_rows()` (line 396): truncated names no longer end in `,...`.
- Removed `breakpoint()`.
- Updated the module docstring (lines 21 to 22).

## Verification

- Live run, `python3 -B quota.py -p antigravity --fresh` (about 1 s), at about 12:55:

  ```
  Antigravity  Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Argon...  78%   ████████░░  3h 22m  20 models
  Antigravity  Claude Opus 5.5, Claude Sonnet 5.5, GPT-OSS 120B   100%  ██████████  4h 57m  7 models
  ```

  Reset times: 2026-11-25 21:16:48Z and 22:45:43Z.
- The 27 names in the two pools match the `agy models` output exactly.
- The account on the Windows server matches the account the WSL `agy` used. The account identity is not recorded here.
- `--json --raw`: the CSRF token does not appear in the output, and `errors` is empty.
- `-c` (compact) output works.
- Legacy path: a local stub server enforcing `X-Codeium-Csrf-Token`. The correct token returns rows; a wrong token returns the 401 reason.
- A stale hub record fails in about 0.2 s with `no response`.
- A wrong token on the live server returns `unauthenticated: invalid CSRF token`.

## Open items and caveats

1. `quota.py` cannot query the WSL `agy` server. It uses the Windows app's server for the same account. If the two are ever signed into different accounts, `quota.py` will show only the Windows account.
2. `hub_*.json` and the `GetUserStatus` endpoint are undocumented internals. They may change with app updates.
3. I tested only on WSL. The native Windows and macOS code paths use the same logic, but I have not run them. The macOS location for hub records is a guess.
4. When the server is unreachable, `quota.py` still shows the last snapshot, marked "cached". It can be weeks old. The Detail column says so. No maximum age has been added.
5. `--raw` output includes account identity fields from `GetUserStatus` (name, email, plan). Do not paste it publicly.
6. Not yet confirmed: that agent shell commands receive `ANTIGRAVITY_CSRF_TOKEN`. To confirm, run `env | grep ANTIGRAVITY` from an agy shell tool.
7. Decide whether the token copy in Electron's Local Storage log is acceptable (see "Token exposure check").
8. Nothing is committed. `quota.py` is modified and this document is new.

## Re-check commands

These commands do not print token values.

```bash
# Linux-side language_server processes (none expected for the agy CLI)
ps -axo pid,args | grep -i language_server | grep -v grep

# Windows: running language servers and their parent processes
powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"Name like 'language_server%'\" | Select-Object ProcessId,ParentProcessId,CommandLine"

# Hub records, with token values redacted
python3 -c "import json,glob; [print(f, {k: ('<redacted>' if 'token' in k.lower() else v) for k, v in json.load(open(f)).items()}) for f in glob.glob('/mnt/c/Users/user1/.gemini/antigravity/daemon/hub_*.json')]"

# Live quota
python3 -B quota.py -p antigravity --fresh
```
