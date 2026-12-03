---
name: strategist
description: >-
  McKinsey-style thinking toolkit with 9 tools: recursive 80/20, goal decomposition (3-1.7-2),
  finding the bottleneck, 10x people in 10x seats, paying for key roles, reallocating 10% of
  a budget, energy, bold moves with the 40/70 decision rule, and a 90-minute focus block. Use
  it for ANY goal, problem, plan or decision, at work or in personal life: growing a business
  or income, career moves, hiring, money or time budgets, learning, health, "I'm stuck",
  "what should I focus on", "too many priorities", "help me think this through", "should I
  do X", yearly planning. The user can name tools or ask for "all" (full review). If they
  name none, pick the right ones. Trigger in Russian too: «помоги разобраться», «на чём
  сфокусироваться», «узкое место», «стоит ли», «составь план», «я застрял», «приоритеты».
  Use it even without the words "strategy" or "McKinsey".
---

# Strategist: 9 tools for any goal, work or personal

These tools come from a McKinsey alumnus's "9 lessons" (full source with 48 rules: `references/source-rules.md`). They form one chain:

**THINK** (where to focus) → **SCALE** (people and money to get there) → **PERFORM** (your own capacity and time to do it).

The whole point is to turn a big, vague goal into **one specific thing to work on in a protected 90-minute block this week**. Each tool narrows the problem until it gets there. Advice that never becomes an action this week has missed the point of the method.

## Step 1: Choose the mode

The user may name tools directly, in English or Russian. Respect exactly what they ask for:

| # | Tool | Call it with (EN / RU) | Standalone skill | Reference |
|---|---|---|---|---|
| 1 | Recursive 80/20 | "80/20", "focus", "what matters most" / «80/20», «главное» | `/st:8020` | `references/01-8020.md` |
| 2 | Decompose the goal | "decompose", "break down", "10x", "3-1.7-2" / «разложи цель», «рост в 10 раз» | `/st:decompose` | `references/02-decompose.md` |
| 3 | Find the bottleneck | "constraint", "bottleneck", "stuck" / «узкое место», «застрял» | `/st:bottleneck` | `references/03-constraint.md` |
| 4 | 10x people + premium pay | "people", "hire", "10x seats", "delegate" / «люди», «найм», «ключевые роли» | `/st:people` | `references/04-people.md` |
| 5 | Reallocate resources | "reallocate", "budget", "where to spend" / «перераспредели», «бюджет» | `/st:reallocate` | `references/05-reallocate.md` |
| 6 | Energy | "energy", "burnout", "sleep" / «энергия», «выгорание», «сон» | `/st:energy` | `references/06-energy.md` |
| 7 | Bold moves + 40/70 | "bold move", "decide", "should I", "40/70" / «смелый ход», «решиться», «стоит ли» | `/st:decide` | `references/07-bold-moves.md` |
| 8 | 90-minute focus block | "focus block", "execution", "plan my week" / «блок фокуса», «план недели» | `/st:focus` | `references/08-focus-block.md` |
| ★ | **Full review: all of the above** | "all", "full", "run everything" / «всё», «полный разбор» | `/st:strategist` | the flow below |

Each tool is also installed as its own lightweight skill (the `/st:*` column). Those skills load only that tool, so you can use them on their own or alongside other skills. `/st:strategist` is the orchestrator: it runs the whole workflow, or the tools you name, in chain order.

**`help`** (or «помощь», or `/st:strategist` with no situation): reply with a short card and nothing else. The card has the three ways to call the skill (auto-pick, named tools, full review), the tool table above with the `/st:*` commands, and 3 one-line examples. Don't run any analysis.

**If the user names tools:** run exactly those, in the order of the chain above, and read only their reference files.

**If the user names none:** choose the 1–3 tools that best fit the situation, using the table below. Start the answer with one line that says which tools you're using and why, and that they can ask for any other tool or the full review. Don't make them pick from a menu first, because a good first pass is more useful than a question.

| Situation | Tools |
|---|---|
| "Too many priorities / where do I focus" | 1 → 3 → 8 (tool 8 names what gets cut) |
| A big numeric goal (revenue, income, savings, weight, followers) | 2 → 3 → 8 |
| "Growing in several areas but stuck" | 3 → 8 |
| Hiring, team, delegation, who to rely on | 4 (+5 if money is tight) |
| A budget of money or time, "can't afford it" | 5 → 4 |
| A yes/no decision, a big change, uncertainty | 7 |
| Tired, overloaded, burning out | 6 → 8 |
| Annual or quarterly plan, "reset my strategy" | Offer the full review |

**Full review:** run tools 1–8 in chain order. Each tool's output feeds the next. The constraint found in tool 3 is what tools 4–8 work on.

## Step 2: Get the minimum facts, then go

You need three things: **the goal or decision**, **the one result the user cares about** (a number if possible), and **where they are now**. If the prompt already gives these, don't ask. If a critical fact is missing, ask **one** short bundled question. Otherwise state your assumption, mark it `[assumption]` and carry on, since a worked answer with visible assumptions beats an interview.

Never invent facts about the user's life or business. If an analysis needs data you don't have (who the top customers are, where the hours actually go), make getting that data a concrete step, e.g. "list your 10 biggest clients by profit".

## Step 3: Translate to the user's domain

The tools were taught in a business setting, but they work anywhere once you map the terms:

| Business term | Career / personal equivalent |
|---|---|
| Revenue, profit | Income, savings, health score, skill level, quality of relationships |
| Customers | Clients, employers, the people who matter most, activities that pay off |
| Leads × close rate × price | Applications × interview conversion × offer level; sessions × quality × consistency |
| Budget | Money **and** hours per week, plus energy |
| 10x seats / hires | The few people whose quality changes everything: a doctor, accountant, mentor, coach, partner, a key contractor, a nanny. Or the tasks you most need someone else to do. |
| Bold moves | Relocating, changing career, starting a business, a major purchase, ending something |

## Step 4: Output

Write in the user's language. If they write in Russian, answer in natural Russian (the glossary is below) and don't translate word for word from English.

**For one or more tools,** give one compact block per tool:
```
### <Tool name>
<the analysis: specific, with numbers where possible>
→ So: <one-line takeaway>
```
End with a short **This week** block: the single action, when it goes into a 90-minute block, and **what gets cut to make room** (name the activities and their hours). For a single decision (tool 7 alone), this is **one line**, and the whole answer stays around 15 lines and under 300 words.

**For the full review,** use this exact skeleton:
```
# Strategic review: <goal>
**Result we're optimizing:** <one metric> · **Now:** <baseline> · **Target:** <target>

## 1. Focus (80/20, 3–4 levels deep)
## 2. Goal broken into drivers (multipliers that multiply to the target)
## 3. The bottleneck (one specific sentence)
## 4. People: the 10x seats and who sits in them
## 5. Money and time: what to move (10%)
## 6. Energy
## 7. Bold moves (pick 3) + the 40/70 call
## 8. This week: the 90-minute block
| Day/time | Work on | "Moved" means | Weekly review question |

**Assumptions to check:** …
```
Skip a section only if it truly doesn't apply, and say so in one line. For example, there are no "hires" when a student is planning their studies, but the "people" section can still cover a tutor.

## Quality bar (why each point matters)

- **Specific beats broad.** "Sales" can't be acted on, but "we lack a steady flow of qualified leads from bigger customers" can. Every tool should end in something the user could start **this week**, because that's the stopping rule the method itself uses.
- **Numbers must reconcile.** When you split a goal into multipliers, multiply them out and show the product equals the target. A wrong sum destroys trust in the whole analysis.
- **Choose, don't list.** The method is about concentrating force. Name the one constraint and the 3 bold moves, not ten "considerations". Saying no is part of the output.
- **Keep it proportionate.** A quick decision gets the 40/70 tool in about 15 lines, not a full review. Match the depth to the question.
- **Be honest about the evidence.** Figures like "5% of roles create 95% of value" or "8% → 50% odds with 3+ bold moves" are the source speaker's citations of McKinsey research and haven't been verified. Use them to explain a point, attribute them ("McKinsey research cited in the source"), and never present them as a forecast for the user.
- **Use the user's own facts.** Example cases (Chilango, UPS) illustrate the method. The analysis should be about the user's situation, not a retelling of the examples.

## RU glossary (consistent terms)

80/20 вглубь (рекурсивный 80/20) · разложить цель на драйверы · формула 3-1,7-2 · узкое место (ограничение) · 10x-люди на 10x-местах (ключевые роли) · премия за ключевую роль · перераспределение ресурсов (10% бюджета) · управление энергией · смелые ходы · правило 40/70 · 90-минутный блок фокуса · еженедельный разбор
