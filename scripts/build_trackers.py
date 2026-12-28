#!/usr/bin/env python3
"""Keep each journey's tracker table in step with its SKILL.md phases.

Journeys resume from the Phase Status table in references/artifact-templates.md,
so a phase missing there is a phase a resumed run skips. This rebuilds the table
rows from the "### Phase N" headings in SKILL.md (keeping the artifact column
already written for a skill) and fails with --check when they differ.
Run after weave_tgg.py.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEAD = re.compile(r"^### Phase (\d+)\b[^\n]*$", re.M)
SLUG = re.compile(r"\(([a-z0-9-]+(?: \+ [a-z0-9-]+)*)\)")
ROW = re.compile(r"^\| (\d+)(\.?)( [^|]*?)? \| ([^|]+?) \| pending \| ([^|]*?) \| \|$", re.M)


def phases(skill_md):
    text = skill_md.read_text()
    out = []
    for m in HEAD.finditer(text):
        n, line = int(m.group(1)), m.group(0)
        slugs = list(SLUG.finditer(line))
        if not slugs:
            raise SystemExit(f"{skill_md}: no skill slug in heading: {line}")
        skill = slugs[-1].group(1)
        title = re.sub(r"^### Phase \d+\s*\S\s*", "", line[:slugs[-1].start()]).strip()
        body = text[m.end():].split("\n### ", 1)[0]
        art = re.search(r"\*\*Artifact:\*\*([^\n]*)", body)
        docs = re.findall(r"docs/([A-Z0-9-]+\.md)", art.group(1)) if art else []
        out.append((n, title, skill, ", ".join(dict.fromkeys(docs))))
    return out


def rebuild(tpl, ph):
    text = tpl.read_text()
    rows = list(ROW.finditer(text))
    if not rows:
        return None
    by_pos = {(int(r.group(1)), r.group(4).strip()): r for r in rows}
    by_skill = {}
    for r in rows:
        by_skill.setdefault(r.group(4).strip(), r)
    dot = rows[0].group(2)
    labelled = bool(rows[0].group(3))
    lines = []
    for n, title, s, docs in ph:
        old = by_pos.get((n, s)) or by_skill.get(s)
        label = (old.group(3) or "") if old else (" " + title.split(",")[0] if labelled else "")
        art = old.group(5).strip() if old else docs
        lines.append(f"| {n}{dot}{label} | {s} | pending | {art} | |")
    new = "\n".join(lines)
    return text[:rows[0].start()] + new + text[rows[-1].end():]


def main(check):
    bad = []
    for skill_md in sorted(ROOT.glob("*/SKILL.md")):
        tpl = skill_md.parent / "references" / "artifact-templates.md"
        if not tpl.exists() or "| pending |" not in tpl.read_text():
            continue
        ph = phases(skill_md)
        if not ph:
            continue
        new = rebuild(tpl, ph)
        if new is None or new == tpl.read_text():
            continue
        bad.append(skill_md.parent.name)
        if not check:
            tpl.write_text(new)
    if bad:
        print(("out of step: " if check else "rebuilt: ") + ", ".join(bad))
    return 1 if (check and bad) else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
