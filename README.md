<h1 align="center">strategist</h1>

<p align="center">A suite of Claude skills: 9 McKinsey-style thinking tools for any goal, problem or decision, at work or in personal life. Run the whole workflow, or use any tool on its own. It works in English and Russian.</p>

<p align="center">

![Claude Code](https://img.shields.io/badge/Claude_Code-9_skills-D97757) ![Claude Desktop](https://img.shields.io/badge/Claude_Desktop-.zip-D97757) ![EN + RU](https://img.shields.io/badge/lang-EN%20%2B%20RU-1f6feb) ![No dependencies](https://img.shields.io/badge/dependencies-none-2ea44f) ![Version](https://img.shields.io/badge/version-2.0.0-6e7681)

</p>

The suite turns a big, vague goal into **one specific thing to work on in a protected 90-minute block this week**. It's built from a 48-rule extraction of a McKinsey alumnus's "9 lessons" talk (`McK-Rules.md`). The tools form one chain:

**THINK** (where to focus) → **SCALE** (people and money to get there) → **PERFORM** (your capacity and time to do it)

## Two ways to use it

- **The whole workflow:** `/strategist` runs all 8 tools in chain order (a full review). You can also name the tools you want, or let it choose 1–3 that fit. Type `/strategist help` for the menu.
- **One tool at a time:** each tool is its own lightweight `st-*` skill that loads only that tool. You can combine several, e.g. `/st-bottleneck` + `/st-focus`, or use one alongside any other skill. Combined tools run in chain order, and each one's output feeds the next.

| # | Tool | Standalone skill | What it does | Also triggers on |
|---|---|---|---|---|
| 1 | Recursive 80/20 | `/st-8020` | Applies 80/20 again to each answer (20% → 4% → under 1%) until you reach an action for this week, and names what to say no to | "what matters most", «главное» |
| 2 | Decompose the goal | `/st-decompose` | Writes the goal as multiplied drivers (3 × 1.7 × 2 = 10.2×) and checks the arithmetic | "10x", «разложи цель» |
| 3 | Find the bottleneck | `/st-bottleneck` | Asks one diagnostic question and returns one specific constraint sentence, with its type | "I'm stuck", «узкое место» |
| 4 | 10x people in 10x seats | `/st-people` | Finds the few seats that swing the result, rates who's in them, and does the math on paying a premium | "hire", «ключевые роли» |
| 5 | Reallocate | `/st-reallocate` | Takes a clean sheet and moves 10% of money or time, naming the exact cuts, with the total unchanged | "can't afford", «бюджет» |
| 6 | Energy | `/st-energy` | Covers sleep and training, plus no devices for an hour before bed | "burnout", «выгорание» |
| 7 | Bold moves + 40/70 | `/st-decide` | Gives a 40/70 decision in about 15 lines, or picks 3 bold moves | "should I…", «стоит ли» |
| 8 | 90-minute focus block | `/st-focus` | Plans the block with a defined "moved" output, the cuts that free the time, and a weekly review | "plan my week", «блок фокуса» |
| ★ | Full workflow | `/strategist` | Runs tools 1–8 in order, or the tools you name, or its own picks | "full review", «полный разбор» |

A translation table maps the business terms to career and personal life: customers become the people and activities that pay off, budget becomes money and hours, and 10x seats become your doctor, accountant or mentor.

## Install

```bash
scripts/install.sh
```

The script does three things:
1. **Regenerates the skills.** It rebuilds the 8 `st-*` skills from `skills/strategist/references/`.
2. **Claude Code.** It mirrors all 9 skills into `~/.claude/skills/`, leaving out the test cases. Claude Code picks them up on the next prompt.
3. **Claude Desktop.** It builds `dist/<name>.zip` for each skill. Upload each one in **Settings → Capabilities → Skills → Upload skill**. You only need the ones you'll use. `strategist.zip` contains the whole workflow by itself.

Re-run the script after every edit. The installed copies don't update themselves.

## Usage examples

```
/strategist full review: 3-person agency at $420K, want $1.5M in 2 years
/st-decide Got an offer abroad, +40% pay, partner undecided. Should I take it?
/st-bottleneck /st-focus My newsletter grew on every metric except paid subs (flat at 180)
/st-8020 Which of my 40 clients should I actually focus on?
/strategist Работаю 50 часов в неделю, хочу английский до C1, спорт и копить. На чём сфокусироваться?
```

## One source, many skills

Each tool is written once, in `skills/strategist/references/0N-*.md`. `scripts/build.py` generates every `st-*/SKILL.md` from that file, adding a short shared preamble (language, minimum facts, quality bar, combining rules) and a "next in the chain" pointer. Edit the reference file, never the generated file. Each generated file starts with a comment saying so.

## Tested

Five test cases in the skills' `evals/` folders, each run with and without the skills. I re-checked every number and date in the answers that used the skills.

| Case | Skill | v1 | **v2, with skills** | Without skills |
|---|---|---|---|---|
| Work: full review ($420K → $1.5M) | `/strategist` | 8/8 | **8/8** | 3/8 |
| Personal, in Russian (3 goals, 50-hour week) | `/strategist` | 5/5 | **6/6** (new check: names the cuts) | 4/6 |
| Quick decision (job offer) | `/strategist` | 3/4 | **4/4** (533 → 273 words) | 3/4 |
| Standalone decision | `/st-decide` | — | **5/5** (273 words) | 4/5 |
| Combo: newsletter stuck | `/st-bottleneck` + `/st-focus` | — | **5/5** | 3/5 |
| **Total** | | 16/17 | **28/28** | 17/28 |

Four of the "without skills" answers reuse round-1 outputs for the same prompts. The combo test got a fresh run. The skills cost about 10–20% more tokens because they read the tool instructions. Outputs, grades and benchmarks are in `strategist-workspace/iteration-1/` and `iteration-2/`. The test cases use the `claude plugin eval` layout. To rerun them, go into a skill's folder and run `claude plugin eval . --allow-tools Write,Edit,Bash` (these are paid model runs).

## Repository layout

```
McK-Rules.md               48 rules + every example from the source talk (v1.1)
skills/
  strategist/              orchestrator: mode choice, help, full workflow, domain translation, RU glossary
    references/0N-*.md     the 8 tools (single source of truth)
    references/source-rules.md   copy of McK-Rules.md
    evals/                 3 test cases
  st-8020 … st-focus/      8 standalone tools (generated by scripts/build.py; st-decide and st-focus have evals)
scripts/build.py           generates the st-* skills
scripts/install.sh         build + install for Claude Code + Desktop packages
dist/*.skill               Claude Desktop packages (the .zip copies for uploading are git-ignored)
strategist-workspace/      test outputs, grades, benchmarks per iteration
STATUS.md · CHANGELOG.md
```

## Caveats

- **Statistics:** figures such as "5% of roles create 95% of value", "8% → 50% odds with 3+ bold moves" and "a quarter of working time lost to distraction" are the source speaker's citations of McKinsey and EIU research. They haven't been checked against the original reports. The skills attribute them as cited and never present them as a forecast for you.
- **Not professional advice:** this isn't medical, financial or legal advice. For health issues, `/st-energy` points you to a doctor.
