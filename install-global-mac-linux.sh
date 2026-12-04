#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="$HOME/.gemini/config/skills"

mkdir -p "$TARGET_DIR"
for name in trinity-mate-positioning; do
  rm -rf "$TARGET_DIR/$name"
  cp -R "$SCRIPT_DIR/skills/$name" "$TARGET_DIR/$name"
done

echo "[OK] Installed skill(s) (trinity-mate-positioning) to: $TARGET_DIR"
echo "[TIP] Start a new Antigravity conversation to load the installed skill(s)."
