#!/usr/bin/env python3
"""Import the framework skills from wondelai/skills (MIT) into this library.

Usage: python3 -I scripts/import_upstream.py <path-to-wondelai-skills-clone>

What it does to each upstream skill folder (top-level folders that hold a SKILL.md):
- copies SKILL.md and references/ into this repo under the same slug
- sets metadata.author to The Good Guys and records metadata.adapted-from (MIT credit)
- points install commands and library links at this repo and thegoodguys.la/skills
- removes affiliate tags from book links

Re-run it to pull upstream updates. TGG layers are applied afterwards by
scripts/weave_tgg.py, so they survive a re-import. Hand fixes to imported files do NOT:
a re-import replaces each imported folder whole, and many review fixes live in those files.
Before re-importing, save them (`git diff <last-import-commit> -- <slug>` per skill), re-apply
them afterwards, and never commit a re-import that drops them. The clean-tree check means git
can always restore the previous state.
"""
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {"plugins", "docs", "scripts"}


def transform(text: str) -> str:
    text = re.sub(r"\?tag=wondelai00-20", "", text)
    text = text.replace("wondelai/skills/<slug>", "thegoodguysla/agent-skills/<slug>")
    text = re.sub(r"wondelai/skills/([a-z0-9-]+)", r"thegoodguysla/agent-skills/\1", text)
    text = text.replace("npx skills add wondelai/skills", "npx skills add thegoodguysla/agent-skills")
    text = text.replace("https://skills.wondel.ai/skills/", "https://thegoodguys.la/skills/")
    return text


def fix_frontmatter(text: str) -> str:
    text = re.sub(r"(\n  author: )wondelai\n",
                  r"\1The Good Guys (thegoodguys.la)\n"
                  r"  adapted-from: 'wondelai/skills (MIT, Copyright (c) 2025 Wondel.ai sp. z o.o.)'\n",
                  text, count=1)
    return text


def is_upstream_import(folder: pathlib.Path) -> bool:
    """True only for a folder this script created earlier (its SKILL.md credits wondelai).

    TGG-only skills and anything else that shares an upstream slug are never deleted.
    """
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return False
    return "adapted-from: 'wondelai/skills" in skill_md.read_text()


def refuse_dirty_tree() -> None:
    """Imports replace folders wholesale, so uncommitted edits would be lost."""
    import subprocess
    res = subprocess.run(["git", "status", "--porcelain", "--ignored", "--", str(ROOT)],
                         capture_output=True, text=True, cwd=ROOT)
    if res.returncode != 0:
        raise SystemExit(f"git status failed, refusing to replace folders: {res.stderr.strip()}")
    dirty = [l for l in res.stdout.splitlines() if l.strip() and "__pycache__" not in l]
    if dirty:
        raise SystemExit("Commit or stash your changes first: import_upstream.py replaces imported folders.")



def check_no_symlinks(src: pathlib.Path) -> None:
    files = [src / "SKILL.md"] + sorted((src / "references").glob("*.md"))
    for f in [src, src / "references", *files]:
        if f.is_symlink():
            raise SystemExit(f"refusing symlink in upstream clone: {f}")


def copy_skill_text(src: pathlib.Path, dest: pathlib.Path) -> None:
    """Copy only SKILL.md and references/*.md as regular files; refuse any symlink.

    The upstream clone is third-party content: a symlink there could point at a local
    file and copy it into the public library.
    """
    files = [src / "SKILL.md"] + sorted((src / "references").glob("*.md"))
    for f in files:
        if not f.is_file():
            continue
        target = dest / f.relative_to(src)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(f.read_bytes())


def main(src: str) -> None:
    refuse_dirty_tree()
    src_dir = pathlib.Path(src)
    if src_dir.resolve() == ROOT or ROOT in src_dir.resolve().parents or src_dir.resolve() in ROOT.parents:
        raise SystemExit("refusing to import from the library itself or a folder that contains it")
    count = 0
    for skill in sorted(src_dir.iterdir()):
        if not skill.is_dir() or skill.name.startswith(".") or skill.name in SKIP:
            continue
        if not (skill / "SKILL.md").exists():
            continue
        dest = ROOT / skill.name
        if dest.exists():
            if not is_upstream_import(dest):
                print(f"skipped {skill.name}: local folder is not an upstream import, left untouched")
                continue
            check_no_symlinks(skill)  # before deleting anything
            shutil.rmtree(dest)
        check_no_symlinks(skill)
        copy_skill_text(skill, dest)
        for f in dest.rglob("*.md"):
            t = transform(f.read_text())
            if f.name == "SKILL.md" and f.parent == dest:
                t = fix_frontmatter(t)
            f.write_text(t)
        count += 1
    print(f"imported {count} skills")


if __name__ == "__main__":
    main(sys.argv[1])
