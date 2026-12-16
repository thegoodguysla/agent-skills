#!/usr/bin/env python3
"""Write README.md and .claude-plugin/marketplace.json from catalog.json."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
cat = json.loads((ROOT / "catalog.json").read_text())
skills = cat["skills"]
by_slug = {s["slug"]: s for s in skills}
n_skill = sum(1 for s in skills if s["kind"] == "skill")
n_journey = sum(1 for s in skills if s["kind"] == "journey")


def row(s):
    tag = " (TGG)" if s["origin"] == "tgg" else (" (+TGG layer)" if s["tggLayer"] else "")
    return f"| [{s['slug']}](https://thegoodguys.la/skills/{s['slug']}){tag} | {s['tagline']} | {s['basedOn']} |"


parts = [f"""# The Good Guys Agent Skills

**{len(skills)} free agent skills for Claude, Claude Code, Codex, Cursor and any agent that reads
`SKILL.md`.** {n_skill} expert skills built on the best books in marketing, sales, design, product,
strategy and engineering, plus the AI search, website and reporting skills The Good Guys runs every
day, and {n_journey} guided journeys that run them in order for you.

Browse the library: **https://thegoodguys.la/skills**

## Install

```bash
# Start here: one skill that reads your project and picks what to run
npx skills add thegoodguysla/agent-skills/start-here --global

# Everything
npx skills add thegoodguysla/agent-skills --all --global

# One skill
npx skills add thegoodguysla/agent-skills/storybrand-messaging --global
```

Claude Code plugin marketplace:

```bash
/plugin marketplace add thegoodguysla/agent-skills
/plugin install tgg-skills@tgg-agent-skills
```

Then ask in plain words, or name the skill: "Use website-builder to build my landing page."

## Not sure where to start?

Say "start here". The `start-here` skill reads your project's `docs/` folder, asks at most three
questions, and recommends one journey or skill with the reason and what comes after. Every skill
in the library also ends with a **Next Step**: when its work is done, your agent recommends the one
move that usually follows, so you are never left wondering what to run next. Install only what the
router recommends and your agent will pick the right skill more often.

## What's different here

- **AI search skills** you won't find in book libraries: find the questions buyers ask ChatGPT,
  check whether AI recommends you, write pages AI quotes, and get listed where the answers come from.
- **A website builder** for agency-grade sites: brief first, message first, GSAP-style motion,
  tested in a real browser.
- **Guided journeys with our phases woven in**: "Create a website" now ends with a real build and
  an AI-search-ready launch; "Grow a website" grows from Google and AI assistants, not just CRO.
- **Report skills** we use with clients: AI visibility, competitive intelligence, a first-90-days
  plan and an agency receipts audit.
"""]

parts.append("## Guided journeys\n\n| Journey | What it does | Built from |\n|---|---|---|")
parts += [row(s) for s in skills if s["kind"] == "journey"]
for d in cat["domains"]:
    rows = [row(s) for s in skills if s["kind"] == "skill" and s["domain"] == d["slug"]]
    parts.append(f"\n## {d['name']}\n\n{d['blurb']}\n\n| Skill | What it does | Based on |\n|---|---|---|")
    parts += rows

parts.append("""
## Work with us

The Good Guys builds AI systems that run whole parts of a business: content, SEO and AI search,
outbound, conversations, meeting booking and lead routing. If you want these running for you
instead of by you, book a call at https://thegoodguys.la.

## License and credits

MIT. See [LICENSE](LICENSE). The book-framework skills and the original journeys are adapted from
the MIT-licensed [Wondel.ai skills library](https://github.com/wondelai/skills); several AI search
skills adapt [OnVoyage AI's GTM engineer skills](https://github.com/onvoyage-ai/gtm-engineer-skills)
(MIT). Book and framework names belong to their authors and publishers; these skills summarize
published ideas and are not endorsed by them.
""")
(ROOT / "README.md").write_text("\n".join(parts))

# Claude Code marketplace: one all-in-one plugin plus one per domain and the journeys.
plugins = [{
    "name": "tgg-skills",
    "description": f"All {len(skills)} The Good Guys agent skills and guided journeys",
    "source": "./", "strict": False, "license": "MIT",
    "author": {"name": "The Good Guys", "url": "https://thegoodguys.la"},
    "homepage": "https://thegoodguys.la/skills",
    "skills": [f"./{s['slug']}" for s in skills],
}]
for d in cat["domains"]:
    plugins.append({
        "name": f"tgg-{d['slug']}",
        "description": f"{d['name']}: {d['blurb']}",
        "source": "./", "strict": False, "license": "MIT",
        "author": {"name": "The Good Guys", "url": "https://thegoodguys.la"},
        "homepage": f"https://thegoodguys.la/skills#{d['slug']}",
        "skills": [f"./{s['slug']}" for s in skills if s["domain"] == d["slug"]],
    })
plugins.append({
    "name": "tgg-journeys",
    "description": "Guided journeys that run the library phase by phase",
    "source": "./", "strict": False, "license": "MIT",
    "author": {"name": "The Good Guys", "url": "https://thegoodguys.la"},
    "homepage": "https://thegoodguys.la/skills#journeys",
    "skills": [f"./{s['slug']}" for s in skills if s["kind"] == "journey"],
})
mp = {
    "$schema": "https://anthropic.com/claude-code/marketplace.schema.json",
    "name": "tgg-agent-skills",
    "owner": {"name": "The Good Guys", "url": "https://thegoodguys.la"},
    "metadata": {"description": "The Good Guys agent skills: frameworks from the best business and engineering books plus AI search, website and reporting skills", "version": "1.0.0"},
    "plugins": plugins,
}
d = ROOT / ".claude-plugin"
d.mkdir(exist_ok=True)
(d / "marketplace.json").write_text(json.dumps(mp, indent=2) + "\n")
print("README and marketplace written")
