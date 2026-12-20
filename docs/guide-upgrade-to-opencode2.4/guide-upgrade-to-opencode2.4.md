# Guide: Upgrading OpenCode 1.x to OpenCode 2.4.x on Linux / WSL (Ubuntu 24.04)

This guide walks an agent or operator through safely upgrading an OpenCode 1.x (`opencode-ai@1.19.x`) installation to OpenCode 2.4.x (`@opencode/cli@2.4.1`) on Linux or WSL Ubuntu 24.04 hosts used with **robomate**, migrating `~/.config/opencode/opencode.jsonc` to the verified 2.x schema, verifying the upgrade, and rolling back if needed.

Verified live on Ubuntu 24.04 (`opencode-ai@1.19.3` -> `@opencode/cli@2.4.1`) during robomate Issue #518 / PR #712.

---

## Included Helper Scripts

All scripts live alongside this guide in `scripts/`:

| Script | Purpose |
|---|---|
| `scripts/backup-opencode-1x.sh` | Checks for running `opencode` processes, checks disk space, and backs up `~/.config/opencode`, `~/.local/share/opencode`, `~/.local/state/opencode`, and `~/.cache/opencode`. |
| `scripts/migrate-opencode-config-v2.py` | Backs up `~/.config/opencode/opencode.json[c]`, converts 1.x `mcp.robomate` to 2.x `mcp.servers.robomate` (with `"codemode": false` and object `timeout`), and validates via `opencode debug config --standalone`. |
| `scripts/verify-opencode-v2.py` | Runs isolated, non-destructive verification probes against the installed 2.x binary (`--version`, `debug config --standalone`, `debug agents --standalone`, `codemode: false`, hub-off MCP disable, and optional `--live` model check). |
| `scripts/rollback-opencode-1x.sh` | Stops the 2.x background service, uninstalls `@opencode/cli`, reinstalls `opencode-ai@<version>`, and prints restore steps for the backup. |

---

## Prerequisites & Safety Rules

1. **Between runs only.** Never upgrade a machine that has a live robomate run or active OpenCode 1.x session.
2. **Confirm no `opencode` processes are running:**
   ```sh
   pgrep -af "[o]pencode" || echo "no opencode processes"
   ```
3. **Check disk space:** `~/.local/share/opencode/opencode.db` can be 1 GB+. Confirm at least 2–3 GB free before backing up:
   ```sh
   df -h ~
   ```
4. **Update robomate first (or alongside):** Ensure the robomate checkout referenced in `opencode.jsonc` includes PR #712 (`83d40a9` or later) so the launcher, preflight, doctor, and MCP checker support OpenCode 2.x.

---

## Step 1 — Record Current State & Back Up OpenCode 1.x

Run the backup script (defaults to `~/opencode-1x-backup-<YYYYMMDD-HHMMSS>`):

```sh
bash scripts/backup-opencode-1x.sh
```

Or specify a target backup directory:

```sh
bash scripts/backup-opencode-1x.sh "$HOME/opencode-1x-backup-20261125"
```

What this records and backs up:
- `which -a opencode`, `opencode --version`, and `npm list -g --depth=0`
- `~/.config/opencode` (contains `opencode.jsonc` and `skills/`)
- `~/.local/share/opencode` (contains `auth.json`, `opencode.db`, `-wal`, `-shm`)
- `~/.local/state/opencode`
- `~/.cache/opencode`

---

## Step 2 — Upgrade OpenCode 1.x -> 2.4.x

### Important package-name change (npm)
- OpenCode **1.x** is published on npm as `opencode-ai` (pinned to 1.19.x).
- OpenCode **2.x** is published on npm as `@opencode/cli` (e.g. `2.4.1`).

### Recommended upgrade command (from an existing 1.x install)

```sh
opencode upgrade --major
hash -r
opencode --version
```

On an npm-installed 1.x host, `opencode upgrade --major` automatically detects `Using method: npm`, uninstalls `opencode-ai`, and installs `@opencode/cli@2.x`.

### Pinning a specific 2.4.x version (if needed)

If you want to pin an exact version (e.g. `2.4.1`):

```sh
npm uninstall -g opencode-ai || true
npm install -g @opencode/cli@2.4.1
hash -r
opencode --version
```

Expected output format on 2.x (note the prefix change from bare `1.19.3`):

```text
opencode v2.4.1
```

Confirm there are no shadowing binaries on `PATH`:

```sh
which -a opencode
npm list -g --depth=0
```

---

## Step 3 — Migrate `~/.config/opencode/opencode.jsonc` to 2.x Schema

OpenCode 2.4.1 still reads 1.x flat `mcp.robomate` configs and normalizes them in memory, **but** defaults to **Code Mode on** (hiding `robomate_*` tools inside the `execute` sandbox) unless `"codemode": false` is set on the server entry.

Run the migration script (creates a `.bak-robomate-<timestamp>` backup first):

```sh
python3 scripts/migrate-opencode-config-v2.py
```

The verified 2.x entry shape looks like:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "robomate": {
        "type": "local",
        "command": [
          "uv",
          "run",
          "--locked",
          "--project",
          "/path/to/robomate/active-install",
          "robomate",
          "mcp",
          "--harness",
          "opencode"
        ],
        "disabled": false,
        "codemode": false,
        "timeout": {
          "startup": 1900000,
          "catalog": 1900000,
          "execution": 1900000
        },
        "environment": {
          "HUB_MCP_TIMEOUT_S": "1900"
        }
      }
    }
  }
}
```

Verify the migrated config with OpenCode and robomate:

```sh
opencode debug config --standalone
uv run --locked --project /path/to/robomate python /path/to/robomate/scripts/check-mcp-tools.py /path/to/robomate
```

---

## Step 4 — Verify the Upgraded Binary

Run the isolated verification script (uses disposable `XDG_*` directories and `--standalone`; touches neither your live config nor any hub):

```sh
python3 scripts/verify-opencode-v2.py
```

To also run a short live model check (copies `~/.local/share/opencode/auth.json` into the disposable temp profile and tests JSON `sessionID` capture, `--session` resume, and headless `ask` auto-reject):

```sh
python3 scripts/verify-opencode-v2.py --live --model opencode-go/glm-5.3-flash
```

Stop any background service that may have started during checks:

```sh
opencode service stop || true
```

---

## Step 5 — Rollback Procedure (If Needed)

If you need to return to OpenCode 1.x:

```sh
bash scripts/rollback-opencode-1x.sh 1.19.3 "$HOME/opencode-1x-backup-<timestamp>"
```

What rollback does:
1. Stops the 2.x background service (`opencode service stop`).
2. Uninstalls `@opencode/cli` and installs `opencode-ai@1.19.3` (or `1.19.5`).
3. Prints the exact commands to restore `~/.config/opencode` and `~/.local/share/opencode` from your backup (note: `1.19.3` can read a 2.4.1-migrated `opencode.db`, but restoring the 1.x backup is recommended for a clean state).

---

## Key OpenCode 2.x Behavioral Changes to Know

- **`--standalone` is required for per-child isolation:** Without `--standalone`, `opencode` connects to the shared background service (`opencode serve --service`), which ignores per-child `OPENCODE_CONFIG_CONTENT`. All robomate 2.x launches (`run`, interactive, `ask`, `doctor`, `debug config`) pass `--standalone`.
- **Direct MCP tools require `"codemode": false`:** Set `"codemode": false` under `mcp.servers.robomate` so all 27 `robomate_*` tools are exposed directly instead of through the Code Mode `execute` sandbox.
- **`opencode --version` format changed:** 1.x prints `1.19.3`; 2.x prints `opencode v2.4.1`.
- **CLI flags changed:**
  - `opencode run` dropped `--variant`; use `--model provider/model#variant`.
  - Interactive `opencode` rejects `--model`, `--variant`, and `--fork`; pass `"model": "provider/model#variant"` in `OPENCODE_CONFIG_CONTENT`.
- **Disabling MCP via `OPENCODE_CONFIG_CONTENT`:** 2.x drops partial `mcp.servers.<name>` overrides lacking `type` and `command`. Use `{"mcp":{"servers":{"robomate":{"type":"local","command":["false"],"disabled":true}}}}`.
- **SQLite schema:** Fresh 2.x databases use `session_v2`, `session_message`, and `session_part` (no `session` or `part` tables). Existing 1.x sessions remain readable via `opencode session export`, though fresh 2.x sessions are recommended.
