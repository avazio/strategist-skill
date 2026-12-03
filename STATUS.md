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
