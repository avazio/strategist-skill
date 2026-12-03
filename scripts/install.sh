#!/usr/bin/env bash
# Install the strategist skill into Claude Code and build the Claude Desktop package.
# Usage: scripts/install.sh            (run from anywhere)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/strategist"
DEST="$HOME/.claude/skills/strategist"

# 1. Claude Code: mirror the skill folder (test cases excluded)
mkdir -p "$DEST"
rsync -a --delete --exclude evals "$SRC/" "$DEST/"
diff -rq --exclude evals "$SRC" "$DEST" >/dev/null && echo "Claude Code: installed -> $DEST"

# 2. Claude Desktop: zip as dist/strategist.skill (same layout as skill-creator's packager)
mkdir -p "$ROOT/dist"
rm -f "$ROOT/dist/strategist.skill"
( cd "$ROOT" && zip -qr dist/strategist.skill strategist -x 'strategist/evals/*' '*.DS_Store' )
echo "Claude Desktop: built $ROOT/dist/strategist.skill ($(unzip -Z1 "$ROOT/dist/strategist.skill" | grep -vc '/$') files)"
echo "  -> upload it in Claude Desktop: Settings > Capabilities > Skills"
