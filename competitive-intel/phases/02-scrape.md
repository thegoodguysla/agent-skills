# Phase 2: Scrape

Goal: extract what each brand says about itself, from its own pages.

## Steps

For the client and every competitor:

1. Fetch the homepage. Then fetch, when present: about, services/product, pricing, case studies/work, blog index, and any prominent lead magnet landing page. Use the web fetch tool. If a page is client-rendered and returns a shell, use browser tooling if available, otherwise note "page not readable" and move on. Never guess at content you could not read.

2. Extract per brand:
   - Positioning claim: the headline promise, quoted exactly
   - Messaging pillars: the 2-4 recurring themes across pages
   - Primary offer: what they most want you to buy
   - Differentiation claims: what they say makes them different
   - Pricing signals: published prices, "starting at", or "not publicly visible"
   - Proof: case studies, logos, named results, testimonials (note specifics)
   - Lead magnets: downloadables, tools, newsletters, audits
   - Links: blog, case studies, social profiles (collect URLs for Phase 4)

3. Record the URL of every page you cite. Every quote in the report needs a source link.

## Output

One extraction block per brand using the fields above. Write "not publicly visible" for anything absent. Keep quotes exact; the design grade and synthesis phases depend on their literal wording.

## Judgment rules

- Homepage headline is the positioning claim unless an about page contradicts it; note contradictions, they feed the consistency score.
- Do not editorialize in this phase. Capture, do not judge.
