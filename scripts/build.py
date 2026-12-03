#!/usr/bin/env python3
"""Generate the 8 standalone st-* skills from skills/strategist/references/.

Single source of truth: edit the tool files in skills/strategist/references/,
then run `python3 scripts/build.py` (scripts/install.sh runs it for you).
Works on Python 3.9+, standard library only.
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "skills" / "strategist" / "references"
OUT = ROOT / "skills"

# name, reference file, title, next tool in the chain, description (<= 1024 chars)
TOOLS = [
    ("st-8020", "01-8020.md", "Recursive 80/20", "st-bottleneck",
     "Recursive 80/20 (80/20 of the 80/20): drill a result down 3-4 levels (20%, then 4%, then under 1%) "
     "until you reach one lever you can act on this week, and name what to say no to. Use it when "
     "the user types /st-8020, asks to '80/20' something, has too many priorities, or asks what "
     "really matters in their work, business, customers, habits or goals. RU: «80/20», «главное», "
     "«на чём сфокусироваться», «что важнее всего». Standalone part of the strategist suite; "
     "combine it freely with other st-* tools or other skills."),
    ("st-decompose", "02-decompose.md", "Decompose the goal", "st-bottleneck",
     "Break a big numeric goal into multiplied drivers (e.g. leads x close rate x price, the "
     "3-1.7-2 formula: 3 x 1.7 x 2 = 10.2x), give each a believable multiplier, and check that the "
     "math reconciles. Use it when the user types /st-decompose, wants to 10x revenue, income, "
     "savings, followers or any target, or says a goal feels impossible. RU: «разложи цель», «рост "
     "в 10 раз», «как выйти на N». Standalone part of the strategist suite."),
    ("st-bottleneck", "03-constraint.md", "Find the bottleneck", "st-focus",
     "Theory of Constraints: one diagnostic question to find the ONE bottleneck holding back a "
     "business, project or personal goal, stated as a specific sentence with its type (process, "
     "hire, pricing, partner, avoided decision). Use it when the user types /st-bottleneck, says "
     "they're stuck, or is improving in many areas without results. RU: «узкое место», «я "
     "застрял», «что тормозит». Standalone part of the strategist suite."),
    ("st-people", "04-people.md", "10x people in 10x seats", "st-reallocate",
     "Find the few 10x seats whose performance swings the result, rate who sits in them (1x/3x/10x), "
     "and do the math on paying a premium for top performers. Use it when the user types "
     "/st-people or is hiring, delegating, building a team, or choosing a key person (doctor, "
     "mentor, contractor, assistant). RU: «найм», «ключевые роли», «кого нанять», «делегировать». "
     "Standalone part of the strategist suite."),
    ("st-reallocate", "05-reallocate.md", "Reallocate resources", "st-focus",
     "Clean-sheet reallocation: move 10% of a money or time budget from low-return lines to what "
     "matters most, naming the exact cuts and keeping the total unchanged. Use it when the user "
     "types /st-reallocate, says they can't afford something, or asks where to spend money, hours "
     "or energy. RU: «перераспредели», «бюджет», «нет времени», «не хватает денег». Standalone part "
     "of the strategist suite."),
    ("st-energy", "06-energy.md", "Energy", "st-focus",
     "Treat yourself like an elite athlete: the two biggest energy levers (sleep and training) plus "
     "the no-devices-before-bed rule, tied to when you do your most important work. Use it when the "
     "user types /st-energy or is tired, overloaded or near burnout and wants performance habits "
     "(not medical advice). RU: «энергия», «выгорание», «нет сил», «сон». Standalone part of the "
     "strategist suite."),
    ("st-decide", "07-bold-moves.md", "Bold moves + the 40/70 rule", "st-focus",
     "Make a decision with Colin Powell's 40/70 rule (act once you have 40-70% of the information), "
     "or pick 3 bold moves for a plan. Gives a compact ~15-line call with what would change it. "
     "Use it when the user types /st-decide or asks 'should I...', faces a job offer, relocation, "
     "investment or big change, or is stuck in analysis paralysis. RU: «стоит ли», «решиться», "
     "«смелый ход», «40/70». Standalone part of the strategist suite."),
    ("st-focus", "08-focus-block.md", "90-minute focus block", None,
     "Turn a priority into execution: a protected 90-minute block (no email, messages or meetings), "
     "a defined 'moved' output, the specific cuts that free the time, and a weekly review. Use it "
     "when the user types /st-focus, wants to plan their week, keeps not getting to the important "
     "thing, or needs to start on a goal tomorrow. RU: «блок фокуса», «план недели», «не успеваю "
     "главное». Standalone part of the strategist suite."),
]

SHARED = """## How to run this tool

- **Language:** answer in the user's language. In Russian, use natural Russian, not a word-for-word translation.
- **Minimum facts:** you need the goal or decision, the one result that matters (a number if possible) and where the user is now. If one is critical and missing, ask **one** bundled question. Otherwise mark the assumption `[assumption]` and carry on. Never invent facts about the user's life or business.
- **Any domain:** map the business terms to the user's situation. Revenue becomes income, health or skill level; customers become the people and activities that pay off; budget means money **and** hours; key hires include a doctor, mentor or contractor.
- **Quality:** be specific, not broad. Numbers must reconcile, so show the arithmetic. Choose instead of listing. End with something the user can start **this week**.
- **Evidence:** statistics here (McKinsey, EIU) are the source speaker's citations and haven't been verified. Attribute them, and never present them as a forecast for the user.
- **Combining:** if the user called several `st-*` tools (or this tool plus another skill), run the tools in chain order (8020 → decompose → bottleneck → people → reallocate → energy → decide → focus) and feed each one's output into the next. For the full workflow, point the user to `/strategist`.
- **Tool numbers** used below: 1 = `/st-8020`, 2 = `/st-decompose`, 3 = `/st-bottleneck`, 4 = `/st-people`, 5 = `/st-reallocate`, 6 = `/st-energy`, 7 = `/st-decide`, 8 = `/st-focus`.
"""


def build():
    for name, ref, title, nxt, desc in TOOLS:
        assert len(desc) <= 1024, (name, len(desc))
        assert "<" not in desc and ">" not in desc, name  # skill validator forbids angle brackets
        body = (REF / ref).read_text(encoding="utf-8").strip()
        nxt_line = (
            f"\n\n## Next in the chain\nIf the user wants to keep going, the natural next tool is `/{nxt}`. For all tools in order, use `/strategist`."
            if nxt else
            "\n\n## Next in the chain\nThis is the last tool in the chain. For the whole workflow, use `/strategist`."
        )
        text = (
            f"---\nname: {name}\ndescription: >-\n  {desc}\n---\n\n"
            f"<!-- GENERATED by scripts/build.py from skills/strategist/references/{ref}. Edit the source there, not this file. -->\n\n"
            f"# /{name}: {title}\n\n"
            f"A standalone tool from the **strategist** suite (9 McKinsey-style thinking tools). It loads only this tool.\n\n"
            f"{SHARED}\n---\n\n{body}{nxt_line}\n"
        )
        d = OUT / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "SKILL.md").write_text(text, encoding="utf-8")
        print(f"built {d.relative_to(ROOT)}/SKILL.md  ({len(text.splitlines())} lines, desc {len(desc)} chars)")


VERSION = "2.3.0"
PLUGIN = ROOT / "plugin"          # the "st" plugin (generated, committed so the marketplace can serve it)
PLUGIN_NAME = "st"


def to_plugin(text):
    """Rename standalone references for the plugin namespace: /st-decide -> /st:decide, /strategist -> /st:strategist."""
    text = re.sub(r"(?m)^name: st-", "name: ", text)
    text = re.sub(r"(?m)^name: (\d+)$", r"name: '\1'", text)  # YAML would read 8020 as a number
    text = re.sub(r"(?<![\w/])/st-([a-z0-9]+)", r"/st:\1", text)
    text = re.sub(r"(?<![\w/:])/strategist\b", "/st:strategist", text)
    text = text.replace("`st-*`", "`/st:*`")
    return text


def build_plugin():
    if PLUGIN.exists():
        shutil.rmtree(PLUGIN)  # fully generated; never hand-edited
    (PLUGIN / ".claude-plugin").mkdir(parents=True)
    # orchestrator: copy SKILL.md (renamed refs) + references verbatim
    src = OUT / "strategist"
    dst = PLUGIN / "skills" / "strategist"
    shutil.copytree(src / "references", dst / "references")
    (dst / "SKILL.md").write_text(to_plugin((src / "SKILL.md").read_text(encoding="utf-8")), encoding="utf-8")
    # 8 tools: short names inside the plugin (st-decide -> decide)
    for name, *_ in TOOLS:
        short = name[len("st-"):]
        d = PLUGIN / "skills" / short
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(to_plugin((OUT / name / "SKILL.md").read_text(encoding="utf-8")), encoding="utf-8")
    manifest = {
        "name": PLUGIN_NAME,
        "version": VERSION,
        "description": "Strategist: 9 McKinsey-style thinking tools (recursive 80/20, goal decomposition, bottleneck, 10x people, reallocation, energy, 40/70 decisions, 90-minute focus block) for any goal or decision, at work or in personal life. EN + RU. /st:strategist runs the full workflow; /st:8020, /st:decide etc. run one tool.",
        "author": {"name": "avazio"},
        "repository": "https://github.com/avazio/strategist-skill",
        "license": "UNLICENSED",
        "keywords": ["strategy", "decision-making", "80-20", "productivity", "planning", "mckinsey", "russian"],
    }
    shutil.copyfile(ROOT / "assets" / "icon.png", PLUGIN / ".claude-plugin" / "icon.png")  # plugin listing icon
    (PLUGIN / ".claude-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (PLUGIN / "README.md").write_text(
        "# st: the strategist plugin\n\n"
        "Install in Claude Code: `/plugin install st --marketplace avazio/strategist-skill`\n\n"
        "This folder is generated by `scripts/build.py`, so don't edit it by hand. See the repo README.\n\n"
        "| Command | Tool |\n|---|---|\n"
        "| `/st:strategist` | Full workflow: all 8 tools in order, the ones you name, or its own pick (`help` shows the menu) |\n"
        + "".join(f"| `/st:{n[3:]}` | {t} |\n" for n, _, t, _, _ in TOOLS),
        encoding="utf-8")
    # marketplace at repo root: lets Claude Code install the plugin from this repo
    mk = {
        "name": "strategist-skill",
        "owner": {"name": "avazio"},
        "metadata": {"description": "The st (strategist) plugin: 9 McKinsey-style thinking tools for any goal or decision."},
        "plugins": [{"name": PLUGIN_NAME, "source": "./plugin", "version": VERSION,
                     "description": manifest["description"]}],
    }
    (ROOT / ".claude-plugin").mkdir(exist_ok=True)
    (ROOT / ".claude-plugin" / "marketplace.json").write_text(json.dumps(mk, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(1 for _ in (PLUGIN / "skills").glob("*/SKILL.md"))
    print(f"built plugin/ ({PLUGIN_NAME} v{VERSION}, {n} skills) + .claude-plugin/marketplace.json")


CHATGPT = ROOT / "chatgpt"        # Custom GPT pack (generated, committed)
CHATGPT_SRC = ROOT / "scripts" / "chatgpt" / "instructions.md"
GPT_INSTRUCTIONS_LIMIT = 8000     # the GPT editor's Instructions box limit (characters)
GPT_STARTERS = [
    "/help",
    "/all I run a 3-person agency at $420K a year and want $1.5M in 2 years",
    "/decide Got an offer abroad, +40% pay, partner undecided. Should I take it?",
    "Полный разбор: работаю 50 часов в неделю, хочу английский до C1, спорт и копить",
]


def build_chatgpt():
    """Custom GPT pack: instructions (pasted into the GPT editor) + knowledge files (uploaded)."""
    instructions = CHATGPT_SRC.read_text(encoding="utf-8").strip() + "\n"
    assert len(instructions) <= GPT_INSTRUCTIONS_LIMIT, ("GPT instructions too long", len(instructions))
    knowledge = sorted(REF.glob("0*.md")) + [REF / "source-rules.md"]
    for f in knowledge:  # every file the instructions name must exist, and vice versa
        assert f.name in instructions, ("instructions don't mention", f.name)
    if CHATGPT.exists():
        shutil.rmtree(CHATGPT)  # fully generated; never hand-edited
    (CHATGPT / "knowledge").mkdir(parents=True)
    (CHATGPT / "instructions.md").write_text(instructions, encoding="utf-8")
    for f in knowledge:
        shutil.copyfile(f, CHATGPT / "knowledge" / f.name)
    shutil.copyfile(ROOT / "assets" / "icon.png", CHATGPT / "icon.png")
    starters = "".join(f"   - `{s}`\n" for s in GPT_STARTERS)
    (CHATGPT / "README.md").write_text(
        "# Strategist for ChatGPT (Custom GPT)\n\n"
        "This folder is generated by `scripts/build.py`, so don't edit it by hand. "
        "Edit `scripts/chatgpt/instructions.md` or the tool files in `skills/strategist/references/`.\n\n"
        "## Set it up (about 5 minutes, needs a paid ChatGPT plan)\n\n"
        "1. In ChatGPT, open **Explore GPTs → Create**, then the **Configure** tab.\n"
        "2. **Name:** `Strategist`. **Description:** `8 McKinsey-style thinking tools for any goal or decision, work or personal. EN + RU.`\n"
        "3. **Profile picture:** upload `icon.png`.\n"
        f"4. **Instructions:** paste the whole of `instructions.md` ({len(instructions)} of {GPT_INSTRUCTIONS_LIMIT} characters).\n"
        "5. **Conversation starters** (one per box):\n" + starters + ""
        f"6. **Knowledge:** upload all {len(knowledge)} files in `knowledge/`.\n"
        "7. **Capabilities:** none are needed. Leave on whatever you like.\n"
        "8. **Create**, and choose who can see it (Only me, Anyone with the link, or your workspace).\n\n"
        "## Use it\n\n"
        "Type the commands anywhere in a message: `/8020`, `/decompose`, `/bottleneck`, `/people`, "
        "`/reallocate`, `/energy`, `/decide`, `/focus`, `/all`, `/help`. Combine several "
        "(`/bottleneck /focus …`) and they run in chain order. Or just describe the situation and it picks the tools. "
        "These are plain text the GPT reads, not real ChatGPT slash commands.\n\n"
        "## After editing\n\n"
        "Run `python3 scripts/build.py`, then in the GPT editor paste the new `instructions.md` and re-upload any changed knowledge files.\n",
        encoding="utf-8")
    print(f"built chatgpt/ (instructions {len(instructions)}/{GPT_INSTRUCTIONS_LIMIT} chars, {len(knowledge)} knowledge files)")


CHATGPT_PLUGIN = ROOT / "chatgpt-plugin"   # ChatGPT / Codex plugin (generated, committed)


def to_openai(text):
    """ChatGPT has no /slash skill commands: refer to skills by name (/st-decide -> st-decide)."""
    return re.sub(r"(?<![\w/])/(st-[a-z0-9]+|strategist)\b", r"\1", text)


def build_chatgpt_plugin():
    """The 9 standalone skills as one ChatGPT/Codex plugin (.codex-plugin/plugin.json manifest)."""
    if CHATGPT_PLUGIN.exists():
        shutil.rmtree(CHATGPT_PLUGIN)  # fully generated; never hand-edited
    (CHATGPT_PLUGIN / ".codex-plugin").mkdir(parents=True)
    (CHATGPT_PLUGIN / "assets").mkdir()
    shutil.copyfile(ROOT / "assets" / "icon.png", CHATGPT_PLUGIN / "assets" / "icon.png")
    names = ["strategist"] + [n for n, *_ in TOOLS]
    for name in names:
        src, dst = OUT / name, CHATGPT_PLUGIN / "skills" / name
        dst.mkdir(parents=True)
        (dst / "SKILL.md").write_text(to_openai((src / "SKILL.md").read_text(encoding="utf-8")), encoding="utf-8")
        if (src / "references").is_dir():
            shutil.copytree(src / "references", dst / "references")
    manifest = {
        "name": "strategist",
        "version": VERSION,
        "description": "9 McKinsey-style thinking tools (recursive 80/20, goal decomposition, bottleneck, 10x people, "
                       "reallocation, energy, 40/70 decisions, 90-minute focus block) for any goal or decision, at work "
                       "or in personal life. EN + RU. The strategist skill runs the full workflow; st-8020, st-decide "
                       "and the others run one tool.",
        "author": {"name": "avazio"},
        "repository": "https://github.com/avazio/strategist-skill",
        "license": "UNLICENSED",
        "keywords": ["strategy", "decision-making", "80-20", "productivity", "planning", "russian"],
        "skills": "./skills/",
        "interface": {
            "displayName": "Strategist",
            "shortDescription": "Think, decide, focus. EN + RU",
            "longDescription": "Turns a big, vague goal into one specific thing to work on in a protected 90-minute "
                               "block this week. Nine skills: strategist (full review, or it picks the tools), st-8020, "
                               "st-decompose, st-bottleneck, st-people, st-reallocate, st-energy, st-decide and st-focus. "
                               "Works for business, career and personal life, in English and Russian.",
            "developerName": "avazio",
            "category": "Productivity",
            "capabilities": ["Find the one bottleneck", "Make 40/70 decisions", "Plan a 90-minute focus block"],
            "defaultPrompt": [
                "Full review: I run a 3-person agency at $420K a year and want $1.5M in 2 years",
                "Should I take a job offer abroad with +40% pay if my partner is undecided?",
                "Полный разбор: работаю 50 часов в неделю, хочу английский до C1, спорт и копить",
            ],
            "brandColor": "#D97757",
            "composerIcon": "./assets/icon.png",
            "logo": "./assets/icon.png",
        },
    }
    i = manifest["interface"]
    assert len(i["displayName"]) <= 30 and len(i["shortDescription"]) <= 30, "interface name/short description over 30 chars"
    assert len(manifest["description"]) <= 4000 and len(i["longDescription"]) <= 4000
    (CHATGPT_PLUGIN / ".codex-plugin" / "plugin.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (CHATGPT_PLUGIN / "README.md").write_text(
        "# strategist: the ChatGPT / Codex plugin\n\n"
        "Generated by `scripts/build.py` (don't edit by hand). The same 9 skills as the Claude plugin, with an OpenAI "
        "manifest (`.codex-plugin/plugin.json`). Upload `dist/strategist-chatgpt-plugin.zip`; its files sit at the archive root.\n\n"
        "In ChatGPT, skills have no slash commands: ask by name (\"use st-decide on this\", \"strategist full review\"), "
        "pick one with `@`, or just describe the situation.\n", encoding="utf-8")
    # Codex marketplace at repo root: `codex plugin marketplace add avazio/strategist-skill`
    (ROOT / ".agents" / "plugins").mkdir(parents=True, exist_ok=True)
    (ROOT / ".agents" / "plugins" / "marketplace.json").write_text(json.dumps({
        "name": "strategist-skill",
        "interface": {"displayName": "Strategist"},
        "plugins": [{"name": "strategist", "source": "./chatgpt-plugin",
                     "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                     "category": "Productivity"}],
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    left = [str(p.relative_to(CHATGPT_PLUGIN)) for p in CHATGPT_PLUGIN.rglob("SKILL.md") if re.search(r"(?<![\w/])/(st-|strategist\b)", p.read_text(encoding="utf-8"))]
    assert not left, ("slash commands left in", left)
    print(f"built chatgpt-plugin/ (strategist v{VERSION}, {len(names)} skills, .codex-plugin manifest)")


if __name__ == "__main__":
    build()
    build_plugin()
    build_chatgpt()
    build_chatgpt_plugin()
