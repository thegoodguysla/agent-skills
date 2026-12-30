# Maintaining this library

Run steps 2 to 6 in order after any change to skill content. Run step 1 only when pulling a new upstream version:

1. `python3 scripts/import_upstream.py <wondelai-skills-clone>` re-imports the framework skills (MIT). It replaces each imported folder wholesale and refuses to run on a dirty tree. Local edits to imported skills are lost: re-apply them after an import (check `git diff` before committing). TGG originals are never touched.
2. `python3 scripts/weave_tgg.py` re-applies The Good Guys layers (idempotent, marked `<!-- tgg-layer -->`).
3. `python3 scripts/build_trackers.py` rebuilds each journey's tracker table from its SKILL.md phases (`--check` fails if they differ). Journeys resume from that table, so a missing row is a skipped phase.
4. `python3 scripts/build_catalog.py [upstream README]` rebuilds `catalog.json` (the source for thegoodguys.la/skills). It fails on a description over 1,024 characters, or on a new skill with no domain in `DOMAIN_OF`.
5. `python3 scripts/build_router.py` writes the Next Step section on every skill and the start-here index.
6. `python3 scripts/build_readme.py` rebuilds README.md and the plugin marketplace.

Skills never tell the agent to install packages at run time, and never ship binary files (fonts, images, archives): skill scanners read them as text and flag them.

Never commit client material, personal data or keys. Skills are MIT; keep the credits in LICENSE.

## Keeping the originals current

AI tools change fast. Every The Good Guys original carries `metadata.last_verified` in its SKILL.md. At least once a quarter, re-check each one: API endpoints and field names, model names, prices and any platform rules it cites, then update the date. `build_catalog.py` prints a warning for any original not verified in 90 days.
