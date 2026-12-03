#!/usr/bin/env bash
# Build the 8 st-* skills, install all 9 skills into Claude Code, and build Claude Desktop packages.
# Usage: scripts/install.sh            (run from anywhere)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

# 0. Regenerate st-* skills from skills/strategist/references (single source of truth)
python3 "$ROOT/scripts/build.py"

mkdir -p "$ROOT/dist"
n=0
for SRC in "$ROOT"/skills/*/; do
  NAME="$(basename "$SRC")"
  DEST="$HOME/.claude/skills/$NAME"

  # 1. Claude Code: mirror the skill folder (test cases excluded)
  mkdir -p "$DEST"
  rsync -a --delete --exclude evals "$SRC" "$DEST/"
  diff -rq --exclude evals "$SRC" "$DEST" >/dev/null

  # 2. Claude Desktop: dist/<name>.skill (committed) + dist/<name>.zip (same bytes, for the upload dialog)
  rm -f "$ROOT/dist/$NAME.skill" "$ROOT/dist/$NAME.zip"
  ( cd "$ROOT/skills" && zip -qr "$ROOT/dist/$NAME.skill" "$NAME" -x "$NAME/evals/*" '*.DS_Store' )
  cp "$ROOT/dist/$NAME.skill" "$ROOT/dist/$NAME.zip"
  printf '  %-15s Claude Code: ok   Desktop: dist/%s.zip (%s files)\n' \
    "$NAME" "$NAME" "$(unzip -Z1 "$ROOT/dist/$NAME.skill" | grep -vc '/$')"
  n=$((n + 1))
done
echo "Installed $n skills into ~/.claude/skills and built $n Desktop packages in dist/."
echo "Claude Desktop: Settings > Capabilities > Skills > Upload skill, one .zip per skill."
