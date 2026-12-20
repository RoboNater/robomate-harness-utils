#!/usr/bin/env bash
# Roll back OpenCode 2.x (@opencode/cli) to OpenCode 1.x (opencode-ai).
set -euo pipefail

TARGET_V1="${1:-1.19.3}"
BACKUP_DIR="${2:-}"

echo "=== 1. Stopping OpenCode 2.x background service ==="
if command -v opencode >/dev/null 2>&1; then
  opencode service stop 2>&1 || true
fi

echo "=== 2. Switching npm global package back to opencode-ai@${TARGET_V1} ==="
npm uninstall -g @opencode/cli || true
npm install -g "opencode-ai@${TARGET_V1}"
hash -r

echo "=== 3. Verifying restored version ==="
which -a opencode
opencode --version

if [ -n "$BACKUP_DIR" ]; then
  cat <<EOF

=== Optional: Restore backed-up 1.x config & database ===
Stop any running opencode processes first, then run:

  rm -rf "\$HOME/.config/opencode" "\$HOME/.local/share/opencode"
  cp -a "${BACKUP_DIR}/.config/opencode" "\$HOME/.config/opencode"
  cp -a "${BACKUP_DIR}/.local/share/opencode" "\$HOME/.local/share/opencode"
EOF
fi
