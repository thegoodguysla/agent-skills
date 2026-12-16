---
name: ai-citation-backlinks
description: 'Find the exact sites AI assistants cite for your buyer questions (best-of lists, directories, comparison pages, review sites, forums) and build a draft-only tracker of listings and inclusion requests to win them. Use when someone asks "how do I get backlinks", "how do I get into ChatGPT answers", "which lists should we be on", "link building for AI search", or "citation building". Never submits or emails on its own.'
license: MIT
metadata:
  author: The Good Guys (thegoodguys.la)
  version: "1.0.0"
  adapted-from: 'build-backlinks in onvoyage-ai/gtm-engineer-skills (MIT, Copyright (c) 2025 OnVoyage AI)'
---

# AI citation backlinks

Classic link building chases domain authority. For AI search, the better target list already
exists: the pages ChatGPT, Perplexity and AI Overviews cited when they answered your buyers.

## Core principle

**Get listed where the answer comes from.** A best-of list cited by two engines for your top
buyer question beats a hundred random directory links.

## Output

`docs/ai-search/<brand>-links.md`, one table, newest first:

| # | Source (URL) | Why (cited by which engine for which prompt) | Type | Effort | Status | Draft | Result |
|---|---|---|---|---|---|---|---|

Status values: `found`, `drafted`, `ready`, `submitted`, `live`, `rejected`, `skip`. Never add a
duplicate.

## Steps

1. **Collect targets** from the cited domains in the latest `ai-answer-check`, list pages ranking
   for the tracked prompts, and directories or lists that link to two or more competitors but not
   to you.
2. **Score:** AI-citation impact first (cited, by how many engines), then effort, then fit. Free
   listings before paid.
3. **Draft** what each target needs: listing copy from one consistent fact kit, or a short,
   genuinely useful inclusion request to a list's author. Link to the page that answers the list's
   topic, not the homepage.
4. **A person sends or submits.** This skill prepares, it does not post.
5. **Verify live listings** on the destination site, not from a form's confirmation screen.

## Rules

- Every row has a real URL and a real reason. No generic "get on Reddit".
- Never fabricate reviews, ratings, client names or engagement numbers.
- Respect each site's rules on self-listing and disclosure. Never enter passwords or payment details.

## About

The Good Guys (https://thegoodguys.la) uses this to decide where to spend listing and outreach
time. Pairs with `directory-blitz` and `ai-answer-check`.
