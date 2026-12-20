#!/usr/bin/env bash
# Back up OpenCode 1.x config, data, state, and cache before upgrading to 2.x.
set -euo pipefail

BACKUP_DIR="${1:-$HOME/opencode-1x-backup-$(date -u +%Y%m%d-%H%M%S)}"

echo "=== Checking for running opencode processes ==="
if pgrep -af "[o]pencode" >/dev/null 2>&1; then
  echo "ERROR: Active opencode process(es) detected. Stop all runs before backing up/upgrading:" >&2
  pgrep -af "[o]pencode" >&2
  exit 1
fi
echo "No running opencode processes found."

echo "=== Disk space ==="
df -h "$HOME"

echo "=== Recording current OpenCode installation ==="
mkdir -p "$BACKUP_DIR"
{
  echo "timestamp=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "which_opencode=$(which -a opencode 2>&1 || true)"
  echo "opencode_version=$(opencode --version 2>&1 || true)"
  echo "npm_global=$(npm list -g --depth=0 2>&1 || true)"
} | tee "$BACKUP_DIR/install-info.txt"

echo "=== Backing up OpenCode directories to $BACKUP_DIR ==="
for d in \
  "$HOME/.config/opencode" \
  "$HOME/.local/share/opencode" \
  "$HOME/.local/state/opencode" \
  "$HOME/.cache/opencode"; do
  if [ -e "$d" ]; then
    rel="${d#"$HOME"/}"
    mkdir -p "$BACKUP_DIR/$(dirname "$rel")"
    cp -a "$d" "$BACKUP_DIR/$rel"
    echo "Backed up $d -> $BACKUP_DIR/$rel"
  else
    echo "Skipped (not present): $d"
  fi
done

echo "=== Backup sizes ==="
du -sh "$BACKUP_DIR"/.config "$BACKUP_DIR"/.local "$BACKUP_DIR"/.cache 2>/dev/null || du -sh "$BACKUP_DIR"
echo "Backup complete: $BACKUP_DIR"
