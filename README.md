<h1 align="center">strategist</h1>

<p align="center">A Claude skill with 9 McKinsey-style thinking tools for any goal, problem or decision, at work or in personal life. It works in English and Russian.</p>

<p align="center">

![Claude Code](https://img.shields.io/badge/Claude_Code-skill-D97757) ![Claude Desktop](https://img.shields.io/badge/Claude_Desktop-.skill-D97757) ![EN + RU](https://img.shields.io/badge/lang-EN%20%2B%20RU-1f6feb) ![No dependencies](https://img.shields.io/badge/dependencies-none-2ea44f) ![Version](https://img.shields.io/badge/version-1.0.0-6e7681)

</p>

The skill turns a big, vague goal into **one specific thing to work on in a protected 90-minute block this week**. It's built from a 48-rule extraction of a McKinsey alumnus's "9 lessons" talk (`McK-Rules.md`). The tools form one chain:

**THINK** (where to focus) → **SCALE** (people and money to get there) → **PERFORM** (your capacity and time to do it)

## The 9 tools

| # | Tool | What it does | Ask with |
|---|---|---|---|
| 1 | Recursive 80/20 | Applies 80/20 again to each answer (20% → 4% → under 1%) until you reach an action for this week | "80/20 this", «80/20», «главное» |
| 2 | Decompose the goal | Writes the goal as multiplied drivers (3 × 1.7 × 2 = 10.2×) and checks the arithmetic | "break down", "10x", «разложи цель» |
| 3 | Find the bottleneck | Asks one diagnostic question and returns one specific constraint sentence | "bottleneck", "stuck", «узкое место» |
| 4 | 10x people in 10x seats | Finds the few seats that swing the result, then does the math on paying a premium | "hire", "delegate", «ключевые роли» |
| 5 | Reallocate | Takes a clean sheet and moves 10% of money or time, with the total unchanged | "budget", "where to spend", «перераспредели» |
| 6 | Energy | Covers sleep and training, plus no devices for an hour before bed | "burnout", "energy", «выгорание» |
| 7 | Bold moves + 40/70 | Picks 3 bold moves; decides once you have 40–70% of the information | "should I…", "40/70", «стоит ли» |
| 8 | 90-minute focus block | Plans the block with a defined "moved" output and a weekly review | "plan my week", «блок фокуса» |
| ★ | Full review | Runs tools 1–8 in order; each output feeds the next | "all", "full review", «полный разбор» |

**How it chooses tools:**
- **You name tools:** it runs exactly those.
- **You name none:** it picks the 1–3 that fit and says which. It doesn't make you choose from a menu first.
- **You ask for a full review:** it runs all 8, using a fixed outline.

A translation table maps the business terms to career and personal life: customers become the people and activities that pay off, budget becomes money and hours, and 10x seats become your doctor, accountant or mentor.

## Install

**Claude Code** and **Claude Desktop**, in one step:

```bash
scripts/install.sh
```

The script does two things:
- **Claude Code:** mirrors `strategist/` into `~/.claude/skills/strategist`, leaving out the test cases. Claude Code picks it up on the next prompt.
- **Claude Desktop:** builds `dist/strategist.skill`. Upload it in **Settings → Capabilities → Skills**, or click **Save skill** on the file card. Skills must be enabled on your account.

Re-run the script after every edit to `strategist/`. The installed copy doesn't update itself.

## Usage examples

```
I run a 3-person agency at $420K and want $1.5M in 2 years. Full review.
Got an offer abroad, +40% pay, partner undecided. 40/70 this.
Работаю 50 часов в неделю, хочу английский до C1, спорт и копить. На чём сфокусироваться?
Find my bottleneck: the newsletter grew in 5 areas but subscribers are flat.
```

## Tested

There are 3 test cases in `strategist/evals/`. Each was run with the skill and without it, and every number in the with-skill answers was re-checked independently.

| Case | With skill | Without skill |
|---|---|---|
| Work: full review ($420K → $1.5M) | **8/8** | 3/8 |
| Personal, in Russian (3 competing goals, 50-hour week) | **5/5** | 4/5 |
| Quick decision (job offer, 40/70) | 3/4 | 3/4 |
| **Total** | **16/17** | **10/17** |

The skill costs about 17% more tokens and about 24 s more per answer, because it reads the tool references. Full outputs, grades and the benchmark are in `strategist-workspace/iteration-1/`. The test cases use the `claude plugin eval` layout, so you can rerun them from `strategist/` with `claude plugin eval . --allow-tools Write,Edit,Bash`. Those are billed model runs.

**Known issues (v1):** single-decision answers run long (533 words against a target of about 15 lines). In the Russian case, the skill didn't list what to cut to free up hours.

## Repository layout

```
McK-Rules.md            48 rules + every example from the source talk (v1.1)
strategist/             the skill
  SKILL.md              router: choose the mode, minimum facts, domain translation, output, quality bar, RU glossary
  references/01-08-*.md one file per tool: steps, examples, pitfalls, output template
  references/source-rules.md   copy of McK-Rules.md, so the skill can trace any rule
  evals/                3 test cases (prompt, expected outcome, graders)
strategist-workspace/   test run outputs, grading, benchmark
dist/strategist.skill   Claude Desktop package (built by scripts/install.sh)
scripts/install.sh      install for Claude Code + build the Desktop package
STATUS.md               current state and what's left
CHANGELOG.md            version history
```

## Caveats

- **Statistics:** figures such as "5% of roles create 95% of value", "8% → 50% odds with 3+ bold moves" and "a quarter of working time lost to distraction" are the source speaker's citations of McKinsey and EIU research. They haven't been checked against the original reports. The skill attributes them as cited and never presents them as a forecast for you.
- **Not professional advice:** this isn't medical, financial or legal advice. For health issues the energy tool points you to a doctor.
