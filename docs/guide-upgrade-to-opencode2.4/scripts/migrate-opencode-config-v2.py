#!/usr/bin/env python3
"""Migrate ~/.config/opencode/opencode.json[c] from 1.x flat mcp.robomate to 2.x mcp.servers.robomate.

Creates a timestamped backup beside the config file before writing, preserves
the existing robomate command and environment, sets codemode=false and object
timeouts (1900000 ms), and validates the result with `opencode debug config --standalone`.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def parse_jsonc(text: str) -> dict[str, Any]:
    tokens = r'"(?:\\.|[^"\\])*"|//[^\r\n]*|/\*[\s\S]*?\*/'
    stripped = re.sub(tokens, lambda m: " " if m[0].startswith("/") else m[0], text)
    trailing = r'"(?:\\.|[^"\\])*"|,\s*(?=[}\]])'
    stripped = re.sub(trailing, lambda m: "" if m[0].startswith(",") else m[0], stripped)
    data = json.loads(stripped)
    if not isinstance(data, dict):
        raise ValueError("OpenCode config root must be a JSON object")
    return data


def find_config(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()
    base = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config").expanduser()
    for name in ("opencode.jsonc", "opencode.json"):
        candidate = base / "opencode" / name
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"No opencode.jsonc or opencode.json found under {base / 'opencode'}")


def migrate_entry(entry: dict[str, Any]) -> dict[str, Any]:
    timeout_raw = entry.get("timeout", 1900000)
    if isinstance(timeout_raw, dict):
        execution = int(timeout_raw.get("execution", 1900000))
        timeout = {
            "startup": int(timeout_raw.get("startup", execution)),
            "catalog": int(timeout_raw.get("catalog", execution)),
            "execution": execution,
        }
    else:
        ms = int(timeout_raw) if isinstance(timeout_raw, int | float) else 1900000
        timeout = {"startup": ms, "catalog": ms, "execution": ms}

    env = dict(entry.get("environment") or {})
    env.setdefault("HUB_MCP_TIMEOUT_S", str(timeout["execution"] // 1000))

    disabled = entry.get("disabled")
    if disabled is None:
        disabled = not bool(entry.get("enabled", True))

    migrated: dict[str, Any] = {
        "type": entry.get("type", "local"),
        "command": entry["command"],
        "disabled": bool(disabled),
        "codemode": False,
        "timeout": timeout,
        "environment": env,
    }
    return migrated


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", help="Explicit path to opencode.json or opencode.jsonc")
    parser.add_argument("--dry-run", action="store_true", help="Print migrated JSON without writing")
    args = parser.parse_args()

    cfg_path = find_config(args.config)
    data = parse_jsonc(cfg_path.read_text(encoding="utf-8"))
    mcp = data.get("mcp")
    if not isinstance(mcp, dict):
        print(f"ERROR: no 'mcp' object found in {cfg_path}", file=sys.stderr)
        return 1

    if isinstance(mcp.get("servers"), dict) and isinstance(mcp["servers"].get("robomate"), dict):
        source_entry = mcp["servers"]["robomate"]
    elif isinstance(mcp.get("robomate"), dict):
        source_entry = mcp.pop("robomate")
    else:
        print(f"ERROR: no mcp.robomate or mcp.servers.robomate entry in {cfg_path}", file=sys.stderr)
        return 1

    servers = mcp.setdefault("servers", {})
    if not isinstance(servers, dict):
        print("ERROR: mcp.servers is not an object", file=sys.stderr)
        return 1
    servers["robomate"] = migrate_entry(source_entry)
    data.setdefault("$schema", "https://opencode.ai/config.json")

    rendered = json.dumps(data, indent=2) + "\n"
    if args.dry_run:
        print(rendered)
        return 0

    stamp = datetime.datetime.now(datetime.UTC).strftime("%Y%m%d-%H%M%S")
    backup = cfg_path.with_name(f"{cfg_path.name}.bak-robomate-{stamp}")
    shutil.copy2(cfg_path, backup)
    print(f"Backed up {cfg_path} -> {backup}")

    tmp = cfg_path.with_name(f"{cfg_path.name}.tmp")
    tmp.write_text(rendered, encoding="utf-8")
    os.replace(tmp, cfg_path)
    print(f"Updated {cfg_path} to OpenCode 2.x schema.")

    if shutil.which("opencode"):
        probe = subprocess.run(
            ["opencode", "debug", "config", "--standalone"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if probe.returncode != 0:
            print(f"WARNING: opencode debug config --standalone exited {probe.returncode}: {probe.stderr}", file=sys.stderr)
            return probe.returncode
        print("Verified with `opencode debug config --standalone`: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
