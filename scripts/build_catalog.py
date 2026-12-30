#!/usr/bin/env python3
"""Build catalog.json: one entry per skill, the source for README tables and thegoodguys.la/skills.

Usage: python3 -I scripts/build_catalog.py [upstream-README.md]
The optional upstream README (wondelai/skills) supplies the short tagline and the
"based on" credit for imported skills. Entries already in catalog.json keep those
fields when the README is not given.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

DOMAINS = [
    ("ai-search", "AI Search", "Get found, named and cited by Google, ChatGPT, Perplexity and AI Overviews."),
    ("marketing", "Marketing", "Messages people remember, repeat and act on."),
    ("sales", "Sales", "Offers, persuasion, pipeline and pricing."),
    ("design", "Design & UX", "Interfaces and websites that look agency-made and feel effortless."),
    ("product", "Product", "Find the job, test the idea, build what sticks."),
    ("strategy", "Strategy", "Diagnose the challenge, pick the market, beat the field."),
    ("team", "Team", "Run the business and the people who run it."),
    ("code", "Code", "Readable, changeable code, and agents that write it well."),
    ("architecture", "Architecture", "Systems that scale, survive production and stay fast."),
]

DOMAIN_OF = {}
for d, slugs in {
    "ai-search": "ai-visibility-report ai-prompt-research ai-answer-check seo-geo-content content-fact-check ai-citation-backlinks directory-blitz",
    "marketing": "storybrand-messaging made-to-stick contagious one-page-marketing scorecard-marketing obviously-awesome",
    "sales": "hundred-million-offers negotiation influence-psychology predictable-revenue cro-methodology monetizing-innovation",
    "design": "website-builder top-design refactoring-ui web-typography ux-heuristics design-everyday-things lean-ux microinteractions steve-jobs-design-review ios-hig-design",
    "product": "jobs-to-be-done hooked-ux improve-retention lean-startup design-sprint continuous-discovery inspired-product mom-test 37signals-way lean-analytics",
    "strategy": "start-here competitive-intel first-90-days-plan agency-receipts-audit crossing-the-chasm blue-ocean-strategy cold-start-problem good-strategy-bad-strategy",
    "team": "traction-eos drive-motivation high-output-management team-topologies",
    "code": "clean-code pragmatic-programmer refactoring-patterns software-design-philosophy working-with-legacy-code technical-documentation harness-audit",
    "architecture": "clean-architecture domain-driven-design ddia-systems system-design release-it high-perf-browser",
}.items():
    for s in slugs.split():
        DOMAIN_OF[s] = d

# Guided journeys: grid (verb x object) plus deep dives.
JOURNEY_GRID = {
    "create-business": ("create", "business"), "create-website": ("create", "website"), "create-app": ("create", "app"),
    "improve-business": ("improve", "business"), "improve-website": ("improve", "website"), "improve-app": ("improve", "app"),
    "grow-business": ("grow", "business"), "grow-website": ("grow", "website"), "grow-app": ("grow", "app"),
}
DEEP_DIVES = ["get-recommended-by-ai", "conversion-optimization", "improve-code-quality",
              "remove-technical-debt", "design-code-architecture", "architecture-optimization"]

TGG_TAGLINES = {
    "ai-visibility-report": "Does ChatGPT recommend you or a competitor? A scored, sourced report",
    "ai-prompt-research": "The questions your buyers ask AI, scored by how winnable they are",
    "ai-answer-check": "Weekly share of AI answers, who gets named instead, and what they cite",
    "seo-geo-content": "Pages built to rank on Google and get quoted by AI assistants",
    "content-fact-check": "Catch invented stats, dead links and unproven claims before you publish",
    "ai-citation-backlinks": "Get listed in the exact sources AI engines cite for your buyers",
    "directory-blitz": "Dozens of directory listings in one sitting, from one fact kit",
    "website-builder": "Brief to agency-grade site: message first, GSAP motion, browser-tested",
    "competitive-intel": "A data-backed competitive report: positioning, search, authority, design",
    "first-90-days-plan": "What a senior growth lead would do first, and what to stop",
    "agency-receipts-audit": "Public-data check of what your agency actually delivered",
    "get-recommended-by-ai": "Guided journey: from invisible to named and cited by AI assistants",
    "start-here": "Not sure where to begin? Reads your project and picks the one skill or journey to run next",
}
TGG_BASED_ON = {
    "ai-visibility-report": "The Good Guys AI visibility method, run on live ChatGPT and Perplexity answers",
    "ai-prompt-research": "The Good Guys weekly AI search engine (adapted from OnVoyage AI's GTM engineer skills)",
    "ai-answer-check": "The Good Guys weekly AI search engine",
    "seo-geo-content": "The Good Guys content system (adapted from OnVoyage AI's GTM engineer skills)",
    "content-fact-check": "The Good Guys content system (adapted from OnVoyage AI's GTM engineer skills)",
    "ai-citation-backlinks": "The Good Guys AI search engine (adapted from OnVoyage AI's GTM engineer skills)",
    "directory-blitz": "The Good Guys listing playbook",
    "website-builder": "The Good Guys website build flow",
    "competitive-intel": "The Good Guys Compound Score method",
    "first-90-days-plan": "The Good Guys growth judgment rubric",
    "agency-receipts-audit": "The Good Guys fairness rules for agency reviews",
    "get-recommended-by-ai": "Orchestrates 8 skills, from ai-visibility-report to ai-answer-check",
    "start-here": "The Good Guys router: every skill and journey in the library, mapped to the goal it serves",
}


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---", text, flags=re.S)
    fm = m.group(1) if m else ""
    name = re.search(r"^name: ['\"]?(.*?)['\"]?$", fm, flags=re.M).group(1)
    d = re.search(r"^description: (.*)$", fm, flags=re.M).group(1).strip()
    if d[:1] in "'\"":
        d = d[1:-1].replace("''", "'")
    if len(d) > 1024:
        raise SystemExit(f"{name}: description is {len(d)} characters; the Agent Skills limit is 1024")
    return name, d


def parse_readme(path):
    out = {}
    for line in pathlib.Path(path).read_text().splitlines():
        m = re.match(r"^\| \[([a-z0-9-]+)\]\([^)]*\) \| (.*?) \| (.*) \|$", line)
        if m:
            based = re.sub(r"\?tag=wondelai00-20", "", m.group(3))
            out[m.group(1)] = {"tagline": m.group(2), "basedOn": based}
    return out


def phases(text):
    return len(re.findall(r"^### Phase \d+", text, flags=re.M))


def plain(md):
    md = re.sub(r"\[\*?\"?([^\]]*?)\"?\*?\]\([^)]*\)", r"\1", md)
    return md.replace("*", "").replace('"', "")


def stale_warn(root, max_days=90):
    """Warn (never fail) when a TGG original has not been re-verified in max_days.
    AI tools, endpoints and model names change fast, so each original carries
    metadata.last_verified and gets re-checked at least quarterly."""
    import datetime
    today = datetime.date.today()
    for f in sorted(root.glob("*/SKILL.md")):
        m = re.search(r'last_verified:\s*"(\d{4}-\d{2}-\d{2})"', f.read_text())
        if m:
            age = (today - datetime.date.fromisoformat(m.group(1))).days
            if age > max_days:
                print(f"WARNING {f.parent.name}: last verified {age} days ago; re-check tools, endpoints and models")


def main():
    readme = parse_readme(sys.argv[1]) if len(sys.argv) > 1 else {}
    old = {}
    cat_path = ROOT / "catalog.json"
    if cat_path.exists():
        old = {s["slug"]: s for s in json.loads(cat_path.read_text())["skills"]}
    skills = []
    for skill_md in sorted(ROOT.glob("*/SKILL.md")):
        slug = skill_md.parent.name
        text = skill_md.read_text()
        name, desc = frontmatter(text)
        tgg = "adapted-from: 'wondelai" not in text
        woven = "<!-- tgg-layer -->" in text
        up = readme.get(slug) or {k: old.get(slug, {}).get(k) for k in ("tagline", "basedOn")}
        kind = "journey" if slug in JOURNEY_GRID or slug in DEEP_DIVES else "skill"
        entry = {
            "slug": slug,
            "name": name,
            "kind": kind,
            "domain": DOMAIN_OF.get(slug),
            "origin": "tgg" if tgg else "framework",
            "tggLayer": woven,
            "tagline": TGG_TAGLINES.get(slug) or up.get("tagline") or "",
            "basedOn": TGG_BASED_ON.get(slug) or up.get("basedOn") or "",
            "basedOnPlain": plain(TGG_BASED_ON.get(slug) or up.get("basedOn") or ""),
            "description": desc,
        }
        if woven and kind == "journey":
            base = re.sub(r"Orchestrates \d+ skills", "Orchestrates the frameworks", entry["basedOn"])
            while base.endswith(", plus The Good Guys phases"):
                base = base[: -len(", plus The Good Guys phases")]
            entry["basedOn"] = base + ", plus The Good Guys phases"
            entry["basedOnPlain"] = plain(entry["basedOn"])
        if kind == "journey":
            entry["phases"] = phases(text)
            entry["grid"] = JOURNEY_GRID.get(slug)
        skills.append(entry)
    stale_warn(ROOT)
    missing = [s["slug"] for s in skills if s["kind"] == "skill" and not s["domain"]]
    if missing:
        raise SystemExit(f"no domain for: {missing}")
    out = {
        "name": "The Good Guys Agent Skills",
        "repo": "thegoodguysla/agent-skills",
        "start": "start-here",
        "domains": [{"slug": d, "name": n, "blurb": b} for d, n, b in DOMAINS],
        "skills": skills,
    }
    cat_path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    n_sk = sum(1 for s in skills if s["kind"] == "skill")
    n_j = sum(1 for s in skills if s["kind"] == "journey")
    n_t = sum(1 for s in skills if s["origin"] == "tgg")
    print(f"{len(skills)} entries: {n_sk} skills, {n_j} journeys, {n_t} TGG originals")


if __name__ == "__main__":
    main()
