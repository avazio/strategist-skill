# Changelog

## 2.0.0 (2026-12-03)

### Added
- **The suite is now 9 skills.** `/strategist` (orchestrator) plus 8 standalone tools: `/st-8020`, `/st-decompose`, `/st-bottleneck`, `/st-people`, `/st-reallocate`, `/st-energy`, `/st-decide`, `/st-focus`. Each standalone skill loads only its own tool and can be combined with other `st-*` skills or other skills (combined tools run in chain order).
- `scripts/build.py` generates the `st-*` skills from `skills/strategist/references/`, so each tool's content lives in one place.
- `/strategist help` shows the menu card.
- 2 new test cases: `st-decide` on its own, and `st-bottleneck` + `st-focus` together. Also a new check on the Russian case: "names cuts with hours".

### Changed
- The repo moved to `skills/<name>/`. `scripts/install.sh` now builds, installs and packages all 9 skills, and makes `dist/<name>.zip` for Desktop upload.
- Single-decision answers are capped at about 15 lines and under 300 words, with a one-line next step. Measured: 533 → 273 words.
- The focus block (and every "This week" block) must name the specific cuts, with hours, that free the time.

### Results
- Iteration 2: the skills scored 28/28 vs 17/28 without them. Both v1 known issues are fixed.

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
