# Changelog

## 2.3.0 (2026-12-03)

### Added
- **The ChatGPT / Codex plugin** (`chatgpt-plugin/`, uploaded as `dist/strategist-chatgpt-plugin.zip`): the same 9 skills, with OpenAI's manifest (`.codex-plugin/plugin.json`, including the `interface` block, the icon and 3 starter prompts). The skill files are the standalone `st-*` ones, with `/st-decide`-style commands rewritten as skill names, because ChatGPT has no slash commands for skills.
- Tested in Codex CLI 0.154: installed from a temporary local marketplace, it listed all 9 skills, and then I removed it.

### Fixed
- The ChatGPT upload rejected `strategist-chatgpt.zip` (the Custom GPT pack) because it isn't a plugin: its files sit in a `chatgpt/` folder and there's no manifest. That zip is only for the Custom GPT editor; use the new plugin zip for plugin upload.

## 2.2.0 (2026-12-03)

### Added
- **ChatGPT version** (`chatgpt/`): a Custom GPT pack. It has the instructions to paste (5,479 of 8,000 characters), the 9 knowledge files (the 8 tools plus the full rules), the icon, 4 conversation starters and setup steps. In ChatGPT you type the tools as plain-text commands: `/8020`, `/decide`, `/focus`, `/all`, `/help` and the rest.
- `scripts/chatgpt/instructions.md`: a hand-written, shorter orchestrator for ChatGPT. `scripts/build.py` checks that it's under 8,000 characters and names every knowledge file, then copies the tool files unchanged.

### Not tested
- The Custom GPT hasn't been created or run in ChatGPT yet.

## 2.1.1 (2026-12-03)

### Added
- Logo (`assets/logo.svg`, `assets/icon.png`, 1024 px): nested frames narrowing to one orange square, the recursive 80/20. It's shown at the top of the README and used as the plugin icon (`plugin/.claude-plugin/icon.png`).

## 2.1.0 (2026-12-03)

### Added
- **The `st` plugin** (`plugin/`): all 9 skills in one install, with short commands (`/st:strategist`, `/st:8020`, `/st:decompose`, `/st:bottleneck`, `/st:people`, `/st:reallocate`, `/st:energy`, `/st:decide`, `/st:focus`). It passes `claude plugin validate`.
- **The repo is now a plugin marketplace** (`.claude-plugin/marketplace.json`): `claude plugin marketplace add avazio/strategist-skill`, then `claude plugin install st@strategist-skill`.
- `dist/st.plugin`: the whole plugin as one Claude Desktop upload.

### Changed
- `scripts/build.py` also generates the plugin and the marketplace manifest. Inside the plugin, command names are rewritten (`/st-decide` becomes `/st:decide`).
- `scripts/install.sh` now validates, packages and updates the installed plugin. `--standalone` copies the 9 standalone skills into `~/.claude/skills` instead.
- The standalone skills (`skills/`) are unchanged and still available one by one.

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
