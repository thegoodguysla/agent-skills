# Maintaining this library

- `scripts/import_upstream.py <wondelai-skills-clone>` re-imports the framework skills (MIT).
- `scripts/weave_tgg.py` re-applies The Good Guys layers (idempotent, marked `<!-- tgg-layer -->`).
- `scripts/build_catalog.py [upstream README]` rebuilds `catalog.json` (the source for thegoodguys.la/skills).
- `scripts/build_readme.py` rebuilds README.md and the plugin marketplace.

Never commit client material, personal data or keys. Skills are MIT; keep the credits in LICENSE.
