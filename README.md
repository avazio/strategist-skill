<p align="center">
  <img src="assets/icon.png" width="128" alt="strategist logo: nested frames narrowing to one orange square">
</p>

<h1 align="center">strategist</h1>

<p align="center">A suite of Claude skills: 9 McKinsey-style thinking tools for any goal, problem or decision, at work or in personal life. Run the whole workflow, or use any tool on its own. It works in English and Russian.</p>

<p align="center">

![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-D97757) ![Claude Desktop](https://img.shields.io/badge/Claude_Desktop-.plugin-D97757) ![ChatGPT](https://img.shields.io/badge/ChatGPT-plugin-10a37f) ![EN + RU](https://img.shields.io/badge/lang-EN%20%2B%20RU-1f6feb) ![No dependencies](https://img.shields.io/badge/dependencies-none-2ea44f) ![Version](https://img.shields.io/badge/version-2.3.0-6e7681)

</p>

The suite turns a big, vague goal into **one specific thing to work on in a protected 90-minute block this week**. It's built from a 48-rule extraction of a McKinsey alumnus's "9 lessons" talk (`McK-Rules.md`). The tools form one chain:

**THINK** (where to focus) → **SCALE** (people and money to get there) → **PERFORM** (your capacity and time to do it)

## Ways to get it

| You want | Get | Commands |
|---|---|---|
| **Everything, one install** (recommended) | the **`st` plugin**: all 9 skills | `/st:strategist`, `/st:8020`, `/st:decide`, … |
| **Just one or two tools** | a standalone skill, e.g. `st-decide` | `/st-decide` |
| **Only the full workflow** | the standalone `strategist` skill (it has all 8 tools inside) | `/strategist` |
| **ChatGPT or Codex** | the **`strategist` plugin for ChatGPT**: the same 9 skills | ask by name ("use st-decide"), pick with `@`, or just describe the situation |
| **ChatGPT, as a Custom GPT** | the Custom GPT pack in `chatgpt/` | `/decide`, `/all`, … typed in the message |

Use the plugin **or** the standalone skills on one machine, not both, or every skill shows up twice.

- **The whole workflow:** `/st:strategist` runs all 8 tools in chain order (a full review). You can also name the tools you want, or let it choose 1–3 that fit. Type `/st:strategist help` for the menu.
- **One tool at a time:** each tool loads only itself. You can combine several (`/st:bottleneck` + `/st:focus`) or use one alongside any other skill. Combined tools run in chain order, and each one's output feeds the next.

| # | Tool | Plugin command | Standalone skill | What it does | Also triggers on |
|---|---|---|---|---|---|
| 1 | Recursive 80/20 | `/st:8020` | `st-8020` | Applies 80/20 again to each answer (20% → 4% → under 1%) until you reach an action for this week, and names what to say no to | "what matters most", «главное» |
| 2 | Decompose the goal | `/st:decompose` | `st-decompose` | Writes the goal as multiplied drivers (3 × 1.7 × 2 = 10.2×) and checks the arithmetic | "10x", «разложи цель» |
| 3 | Find the bottleneck | `/st:bottleneck` | `st-bottleneck` | Asks one diagnostic question and returns one specific constraint sentence, with its type | "I'm stuck", «узкое место» |
| 4 | 10x people in 10x seats | `/st:people` | `st-people` | Finds the few seats that swing the result, rates who's in them, and does the math on paying a premium | "hire", «ключевые роли» |
| 5 | Reallocate | `/st:reallocate` | `st-reallocate` | Takes a clean sheet and moves 10% of money or time, naming the exact cuts, with the total unchanged | "can't afford", «бюджет» |
| 6 | Energy | `/st:energy` | `st-energy` | Covers sleep and training, plus no devices for an hour before bed | "burnout", «выгорание» |
| 7 | Bold moves + 40/70 | `/st:decide` | `st-decide` | Gives a 40/70 decision in about 15 lines, or picks 3 bold moves | "should I…", «стоит ли» |
| 8 | 90-minute focus block | `/st:focus` | `st-focus` | Plans the block with a defined "moved" output, the cuts that free the time, and a weekly review | "plan my week", «блок фокуса» |
| ★ | Full workflow | `/st:strategist` | `strategist` | Runs tools 1–8 in order, or the tools you name, or its own picks | "full review", «полный разбор» |

A translation table maps the business terms to career and personal life: customers become the people and activities that pay off, budget becomes money and hours, and 10x seats become your doctor, accountant or mentor.

## Install

**Claude Code: the plugin.** This repo is also a plugin marketplace.
```bash
claude plugin marketplace add avazio/strategist-skill
claude plugin install st@strategist-skill
```
Restart Claude Code. The repo is private, so this needs GitHub access to it.

**Claude Desktop: the plugin.** Upload `dist/st.plugin` as a plugin. It's one file with all 9 skills.

**A single skill.**
- **Claude Desktop:** upload `dist/<name>.zip` in **Settings → Capabilities → Skills → Upload skill**, e.g. `st-decide.zip`.
- **Claude Code:** copy `skills/<name>/` into `~/.claude/skills/`.

**Codex CLI: the plugin from this repo.**
```bash
codex plugin marketplace add avazio/strategist-skill
codex plugin add strategist@strategist-skill
```

**ChatGPT: the plugin.** Upload `dist/strategist-chatgpt-plugin.zip` as a plugin. It's generated from `chatgpt-plugin/`, with OpenAI's manifest (`.codex-plugin/plugin.json`) and the 9 skills at the archive root. There are no slash commands in ChatGPT: name the skill ("strategist full review", "use st-decide on this"), pick it with `@`, or describe the situation. Tested by installing it in Codex CLI 0.154 from a local marketplace (all 9 skills listed); the ChatGPT upload itself hasn't been tried yet.

**ChatGPT: a Custom GPT** (the fallback if you'd rather not use a plugin). Follow `chatgpt/README.md`: paste `chatgpt/instructions.md` into the GPT editor's Instructions box, upload the 9 files in `chatgpt/knowledge/`, and use `chatgpt/icon.png` as the picture. Commands like `/decide` or `/all` are plain text the GPT reads, not real ChatGPT slash commands. ChatGPT and Codex also support Agent Skills (`SKILL.md` folders like the ones in `skills/`), but that route hasn't been tested here.

**After editing**, run `scripts/install.sh`. It does three things:
1. Regenerates the standalone skills, the Claude plugin, the marketplace file, the ChatGPT plugin and the Custom GPT pack.
2. Validates them.
3. Rebuilds `dist/` and updates the installed plugin.

The plugin is installed from GitHub, so **push before you update it**. `scripts/install.sh --standalone` copies the 9 standalone skills into `~/.claude/skills` instead.

## Usage examples

```
/st:strategist full review: 3-person agency at $420K, want $1.5M in 2 years
/st:decide Got an offer abroad, +40% pay, partner undecided. Should I take it?
/st:bottleneck /st:focus My newsletter grew on every metric except paid subs (flat at 180)
/st:8020 Which of my 40 clients should I actually focus on?
/st:strategist Работаю 50 часов в неделю, хочу английский до C1, спорт и копить. На чём сфокусироваться?
```

## One source, many skills

The plugin (`plugin/`), the marketplace file (`.claude-plugin/marketplace.json`) and the ChatGPT pack (`chatgpt/`) are generated as well. Inside the plugin, `/st-decide` becomes `/st:decide`. The ChatGPT instructions are a shorter, hand-written orchestrator (`scripts/chatgpt/instructions.md`) because the GPT editor allows 8,000 characters; the build checks the limit and that every knowledge file is named.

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
plugin/                    the st plugin: 9 skills with short names (generated by scripts/build.py)
.claude-plugin/marketplace.json   makes this repo installable as a plugin marketplace
.agents/plugins/marketplace.json  the same for Codex (serves chatgpt-plugin/)
chatgpt-plugin/            the ChatGPT / Codex plugin: same 9 skills, .codex-plugin/plugin.json manifest (generated)
chatgpt/                   Custom GPT pack: instructions.md, knowledge/ (9 files), icon.png, setup README (generated)
scripts/build.py           generates the st-* skills, plugin/, marketplace.json, chatgpt-plugin/ and chatgpt/
scripts/chatgpt/instructions.md   source of the Custom GPT instructions (8,000-character limit)
scripts/install.sh         build + validate + Desktop packages + update the plugin (or --standalone)
dist/st.plugin             the whole plugin, for Claude Desktop
dist/strategist-chatgpt-plugin.zip   the ChatGPT / Codex plugin (git-ignored, built by install.sh)
dist/*.skill               standalone skill packages (the .zip copies for uploading are git-ignored)
strategist-workspace/      test outputs, grades, benchmarks per iteration
assets/                    logo.svg + icon.png (also used as the plugin icon)
STATUS.md · CHANGELOG.md
```

## Caveats

- **Statistics:** figures such as "5% of roles create 95% of value", "8% → 50% odds with 3+ bold moves" and "a quarter of working time lost to distraction" are the source speaker's citations of McKinsey and EIU research. They haven't been checked against the original reports. The skills attribute them as cited and never present them as a forecast for you.
- **Not professional advice:** this isn't medical, financial or legal advice. For health issues, the energy tool points you to a doctor.
