#!/usr/bin/env python3
"""Wire the library together so agents always know what to use next.

1. Fills the Skill Index in start-here/SKILL.md from catalog.json.
2. Writes a "Next Step" section into every other SKILL.md: the phase that follows it in
   each journey it belongs to, the journey to run when you want the whole path, and the
   journey that usually follows a finished journey. Re-runnable: it rewrites only the
   text between the next-step markers.

Usage: python3 -I scripts/build_router.py   (run after build_catalog.py)
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
INSTALL = "npx skills add thegoodguysla/agent-skills/{} --global"

# What usually follows a finished journey, and why.
AFTER_JOURNEY = {
    "create-business": ("create-website", "the positioning and offer are set, so build the page that sells them"),
    "create-website": ("get-recommended-by-ai", "the site is live, so make sure Google and AI assistants find and name it"),
    "create-app": ("grow-app", "it ships, so turn first users into retained, paying ones"),
    "improve-business": ("grow-business", "the foundation is fixed, so put fuel on it"),
    "improve-website": ("grow-website", "the site works, so bring it more of the right visitors"),
    "improve-app": ("grow-app", "the product is sound, so grow activation and retention"),
    "grow-business": ("improve-business", "growth exposes cracks, so tighten what broke"),
    "grow-website": ("conversion-optimization", "more traffic is arriving, so convert more of it"),
    "grow-app": ("improve-app", "growth exposes friction, so fix what slows users down"),
    "get-recommended-by-ai": ("grow-website", "AI now names you, so grow the rest of the funnel"),
    "conversion-optimization": ("grow-website", "the funnel converts, so feed it more visitors"),
    "improve-code-quality": ("remove-technical-debt", "the code is readable, so pay down what still slows you"),
    "remove-technical-debt": ("design-code-architecture", "the debt is down, so set a structure that keeps it down"),
    "design-code-architecture": ("architecture-optimization", "the design is set, so tune it for real load"),
    "architecture-optimization": ("improve-code-quality", "the system scales, so keep the code clean as it grows"),
}

# Skills outside every journey fall back to the journey for their domain.
DOMAIN_JOURNEY = {
    "ai-search": "get-recommended-by-ai", "marketing": "grow-website", "sales": "conversion-optimization",
    "design": "improve-website", "product": "improve-app", "strategy": "create-business",
    "team": "improve-business", "code": "improve-code-quality", "architecture": "design-code-architecture",
}


def journey_phases(text, known):
    """Ordered list of phase skill groups from a journey's map table."""
    m = re.search(r"^## Journey [Mm]ap\n(.*?)(?=^## )", text, flags=re.S | re.M)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not re.match(r"^\d", cells[0]):
            continue
        group = [s for s in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", cells[1]) if s in known]
        if group:
            out.append(group)
    return out


def section(lines):
    body = "\n".join(lines)
    return (
        "<!-- next-step:start -->\n## Next Step\n\n"
        "When this skill's work is done, close with **one** recommended next step and a one-line reason "
        "tied to what the user just finished. Don't list every option.\n\n"
        f"{body}\n"
        "- **Goal changed, or not sure:** `start-here` reads the project's docs/ and picks the right skill.\n\n"
        f"If the recommended skill isn't installed, give the command: `{INSTALL.format('<slug>')}`\n"
        "<!-- next-step:end -->\n"
    )


def put_section(text, sec):
    text = re.sub(r"\n*<!-- next-step:start -->.*?<!-- next-step:end -->\n?", "\n", text, flags=re.S)
    return text.rstrip("\n") + "\n\n" + sec


def main():
    cat = json.loads((ROOT / "catalog.json").read_text())
    by = {s["slug"]: s for s in cat["skills"]}
    known = set(by)
    journeys = {s["slug"]: journey_phases((ROOT / s["slug"] / "SKILL.md").read_text(), known)
                for s in cat["skills"] if s["kind"] == "journey"}

    def tag(slug):
        return by[slug]["tagline"].rstrip(".")

    written = 0
    for slug, s in by.items():
        if slug == "start-here":
            continue
        lines = []
        if s["kind"] == "journey":
            nxt, why = AFTER_JOURNEY[slug]
            lines.append(f"- **Usually next:** `{nxt}`: {why}.")
        else:
            seen = set()
            for j, ph in journeys.items():
                for i, group in enumerate(ph):
                    if slug in group and i + 1 < len(ph):
                        for n in ph[i + 1]:
                            if n not in seen and n != slug and len(seen) < 2:
                                seen.add(n)
                                lines.append(f"- **Next in `{j}`:** `{n}`: {tag(n)}.")
            homes = [j for j, ph in journeys.items() if any(slug in g for g in ph)]
            home = homes[0] if homes else DOMAIN_JOURNEY[s["domain"]]
            verb = "Run the whole path" if homes else "Make it part of a plan"
            lines.append(f"- **{verb}:** `{home}`: {tag(home)}.")
        path = ROOT / slug / "SKILL.md"
        path.write_text(put_section(path.read_text(), section(lines)))
        written += 1

    # Skill index for the router.
    idx = ["## Skill Index", "",
           "Use this when the need is narrow and named. Journeys are in the Goal Router above.", ""]
    for d in cat["domains"]:
        items = [x for x in cat["skills"] if x["kind"] == "skill" and x["domain"] == d["slug"] and x["slug"] != "start-here"]
        idx.append(f"**{d['name']}**: {d['blurb']}")
        idx.append("")
        idx += [f"- `{x['slug']}`: {x['tagline'].rstrip('.')}" for x in items]
        idx.append("")
    router = ROOT / "start-here" / "SKILL.md"
    t = router.read_text()
    t = re.sub(r"<!-- skill-index:start -->.*?<!-- skill-index:end -->",
               "<!-- skill-index:start -->\n" + "\n".join(idx).rstrip() + "\n<!-- skill-index:end -->", t, flags=re.S)
    router.write_text(t)
    print(f"next steps written to {written} skills; index lists {sum(1 for x in cat['skills'] if x['kind']=='skill') - 1} skills")


if __name__ == "__main__":
    main()
