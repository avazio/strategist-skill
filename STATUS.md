# STATUS — McK-Rules
2026-12-03 · v1

**Done:** I pulled every rule from the pasted transcript ("9 lessons from McKinsey") into `McK-Rules.md`. That's 9 lessons and 48 numbered rules (v1.1 after a second line-by-line pass), with every example (Chilango, the 3-1.7-2 math, the tech client, UPS left turns, 10x seats by industry, $150K vs $100K, the $2M reallocation, 8%→50% odds with bold moves, Powell's 40/70 rule, the 90-minute block). The file also has a 10-step weekly checklist and an arithmetic check.
**Known issues:** The speaker's credentials and the McKinsey and EIU statistics are taken from the speaker and not checked against the original sources. The file lists them in "Claims I haven't verified".
**Left (optional):** Check the cited statistics against the original reports. Russian version if needed.
**Session note:** This was a single-pass text extraction and went smoothly. Next time, say up front whether you want a file or an answer in chat only.
- 2026-12-03 v1.1: Ava asked whether anything was missed. A second pass found 6 rules, 1 example and the framing thesis missing. Lesson: do a sentence-by-sentence coverage pass on the first extraction, not a skim.

## strategist skill (2026-12-03, v1)
- Source: `strategist/` (SKILL.md + 8 tool files + source-rules.md); test cases in `strategist/evals/`
- Installed for Claude Code: `~/.claude/skills/strategist` (rsync copy without evals; diff matches the source; the skill shows in the session's skill list)
- Claude Desktop: `dist/strategist.skill` (10 files, no evals), sent to Ava; she has to save or upload it herself
- Tests, iteration 1: 16/17 checks passed with the skill vs 10/17 without. Viewer results in `strategist-workspace/iteration-1/`
- Known issues for v2: single-decision answers run long (533 words); the Russian case didn't list what to cut to free hours
- Note: the Claude Code copy doesn't update itself. After editing `strategist/`, re-run the rsync and re-package

## Repo (2026-12-03)
- Private GitHub repo: https://github.com/avazio/strategist-skill (branch `main`)
- Added: README.md, CHANGELOG.md (1.0.0), .gitignore (excludes local state, viewer pid/log, .playwright-mcp), scripts/install.sh (tested: reinstalled for Claude Code, rebuilt the 10-file .skill)
- Left: Ava's review → v2 fixes (shorter decisions, list the cuts when reallocating) → scripts/install.sh → bump CHANGELOG
- Session note: worked well when each phase was checked against real output (diffs, recomputed numbers, a screenshot). Friction: the first rules extraction was a skim, and Ava had to ask whether anything was missing.

## v2.0.0: the multi-skill suite (2026-12-03)
- 9 skills: `/strategist` (orchestrator plus `help`) and 8 standalone `st-*` tools, generated from `skills/strategist/references/` by `scripts/build.py`
- Installed for Claude Code: all 9 in `~/.claude/skills/` (each diff matches the source; the session shows all 8 `st-*` skills)
- Claude Desktop: `dist/<name>.zip` built for all 9. **Not yet uploaded.** Ava uploads them in Settings → Capabilities → Skills. Account sync folder checked at 15:18: no strategist.
- Tests, iteration 2: 28/28 with the skills vs 17/28 without. Four baselines reuse iteration-1 outputs (same prompts); the combo baseline is a fresh run.
- Left: Desktop uploads (Ava). Optional: run trigger-description optimization for the 9 descriptions. Optional: verify the McKinsey/EIU statistics.

## v2.1.0: the st plugin (2026-12-03)
- `plugin/` = the `st` plugin (9 skills, `/st:*` commands), plus `.claude-plugin/marketplace.json` at the repo root. `claude plugin validate` passes for both (only a warning about the missing optional icon).
- Claude Code: the 9 standalone copies in ~/.claude/skills are replaced by the plugin, installed from the GitHub marketplace as st@strategist-skill v2.1.0 (enabled; diff matches plugin/; about 1,585 always-on tokens).
- Claude Desktop: `dist/st.plugin` is one upload, and Ava uploads it herself. Standalone .zip files are still in dist/.
- Left: the Desktop upload (Ava); an optional plugin icon; untested runs of help and 5 standalone tools.
