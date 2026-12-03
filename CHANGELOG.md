# Changelog

## 1.0.0 (2026-12-03)

### Added
- `McK-Rules.md` v1.1: 9 lessons, 48 rules and every example from the source talk. The arithmetic is re-checked, and the speaker's claims that haven't been verified are marked.
- The `strategist` skill:
  - Lets you name tools, run all of them, or let the skill pick.
  - Has 8 tool references and the full rules bundled as `source-rules.md`.
  - Works in EN and RU, with a domain translation table for career and personal life.
- 3 test cases (work full review, personal in Russian, quick 40/70 decision). Iteration 1 scored 16/17 with the skill vs 10/17 without.
- `scripts/install.sh`: installs into `~/.claude/skills/strategist` and builds `dist/strategist.skill` for Claude Desktop.

### Known issues
- Single-decision answers run longer than the target of about 15 lines.
- The Russian personal case didn't list what to cut when reallocating hours.
