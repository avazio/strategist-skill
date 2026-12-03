#!/usr/bin/env bash
# Build everything, then install into Claude Code and build Claude Desktop packages.
#
#   scripts/install.sh               plugin mode (default): updates the installed "st" plugin
#   scripts/install.sh --standalone  copies the 9 separate skills into ~/.claude/skills instead
#
# Run from anywhere. Don't use both modes on one machine, or every skill shows up twice.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MODE="${1:-plugin}"

# 0. Regenerate st-* skills, the plugin and the marketplace manifest (single source: skills/strategist/references)
python3 "$ROOT/scripts/build.py"
claude plugin validate "$ROOT/plugin" >/dev/null && claude plugin validate "$ROOT" >/dev/null \
  && echo "validate: plugin + marketplace ok"

# 1. Claude Desktop packages
mkdir -p "$ROOT/dist"
rm -f "$ROOT"/dist/*.skill "$ROOT"/dist/*.zip "$ROOT"/dist/*.plugin
( cd "$ROOT/plugin" && zip -qr "$ROOT/dist/st.plugin" . -x '*.DS_Store' )
echo "dist/st.plugin  ($(unzip -Z1 "$ROOT/dist/st.plugin" | grep -c 'SKILL.md$') skills): the whole plugin, one upload"
for SRC in "$ROOT"/skills/*/; do
  NAME="$(basename "$SRC")"
  ( cd "$ROOT/skills" && zip -qr "$ROOT/dist/$NAME.skill" "$NAME" -x "$NAME/evals/*" '*.DS_Store' )
  cp "$ROOT/dist/$NAME.skill" "$ROOT/dist/$NAME.zip"
done
echo "dist/<name>.skill + .zip: 9 standalone skills, one upload each"
( cd "$ROOT" && zip -qr "$ROOT/dist/strategist-chatgpt.zip" chatgpt -x '*.DS_Store' )
echo "dist/strategist-chatgpt.zip: the Custom GPT pack (see chatgpt/README.md)"
( cd "$ROOT/chatgpt-plugin" && zip -qr "$ROOT/dist/strategist-chatgpt-plugin.zip" . -x '*.DS_Store' )
echo "dist/strategist-chatgpt-plugin.zip: the ChatGPT / Codex plugin, files at the archive root"

# 2. Claude Code
if [ "$MODE" = "--standalone" ]; then
  for SRC in "$ROOT"/skills/*/; do
    NAME="$(basename "$SRC")"
    mkdir -p "$HOME/.claude/skills/$NAME"
    rsync -a --delete --exclude evals "$SRC" "$HOME/.claude/skills/$NAME/"
  done
  echo "Claude Code: 9 standalone skills copied into ~/.claude/skills"
else
  if claude plugin marketplace list 2>/dev/null | grep -q 'strategist-skill'; then
    claude plugin marketplace update strategist-skill >/dev/null
    claude plugin update st@strategist-skill >/dev/null || true
    echo "Claude Code: st plugin updated from the strategist-skill marketplace (restart Claude Code to load changes)"
  else
    echo "Claude Code: first-time setup, run:"
    echo "  claude plugin marketplace add avazio/strategist-skill"
    echo "  claude plugin install st@strategist-skill"
  fi
fi
