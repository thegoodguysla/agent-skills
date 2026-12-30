---
name: first-90-days-plan
description: The Good Guys First 90 Days Plan. Use when asked to create a 90-day growth plan, marketing roadmap, "what would a CMO do first" analysis, or growth prioritization for a brand. Takes a brand name, URL, product description, channels tried, and one growth goal. Produces a co-branded PDF with a binding-constraint diagnosis, one channel bet, a month-by-month plan, an explicit stop-doing list, and an honest DIY-vs-help verdict. Uses DataForSEO data plus a judgment rubric.
license: MIT
metadata:
  last_verified: "2026-12-30"  # tools, endpoints and model names re-checked on this date
  author: The Good Guys (thegoodguys.la)
  version: "1.0.0"
---

# First 90 Days Plan

The plan a senior CMO would run if they started Monday, including what to stop doing. This tool sells judgment by giving judgment away; the rubric keeps it consistent, the operator edit pass keeps it senior. Engine rules mandatory (`engine.md`). Judgment logic in `judgment-rubric.md`. Output in `template.md`.

## Inputs

Engine intake plus: channels tried so far and rough result per channel (one line each), ONE growth goal for the next two quarters (their words), team size doing marketing today.

## Workflow

### Phase 1: Scan (30-40 min, ~$0.40)
Scrape client site (positioning quote, offer, proof, lead magnets, logo, brand color). Pull: domain rank overview, ranked keywords (limit 10), backlinks summary. Quick 2-competitor mini-scan (domain overview + positioning quote each; discover competitors via one category search if none known). On_page instant-pages check of the homepage (speed, clarity signals). One AI-visibility spot-check (llm_ment_search on their domain + one category question) since it increasingly changes the content recommendation. Technologies detection for plumbing gaps (analytics, email capture, pixels).

### Phase 2: Diagnose the binding constraint
Apply `judgment-rubric.md` section 1. Exactly ONE of: Positioning (nobody understands or believes the claim), Traffic (understood, but nobody arrives), Conversion (they arrive, nothing happens), Retention/Monetization (they buy once, economics leak), or Plumbing (can't measure anything, so nothing compounds). The evidence table must show why the chosen constraint beats the runner-up. A plan without a single named constraint is rejected; "several things" is a diagnosis failure.

### Phase 3: The bet
One channel/motion bet for the 90 days per rubric section 2, chosen by: where their ICP already concentrates, what their proof supports, what one person (plus AI leverage) can actually run, and what the goal's math requires. Name what the bet deliberately ignores.

### Phase 4: The plan
Month 1 (fix the constraint + plumbing floor), Month 2 (run the bet at full cadence), Month 3 (double down on what data says, kill what it kills). 5-8 actions per month, each with an owner-shape ("founder, 2h/wk", "contractor", "automatable"), and per rubric section 3 write the STOP-DOING list: 3-5 current activities to stop (never padded with invented ones), each with the reason and what the freed hours go to. Set the 5-metric baseline (from the scan, real numbers, today's values) so month 3 has a scoreboard.

### Phase 5: The verdict
Engine closing block, with this tool's specific honest read per rubric section 4: which parts of the plan they genuinely do not need help with, and the one hard thing (typically: the constraint is strategy-shaped or the system needs building and running). The verdict must be capable of saying "you can run all of this yourself"; if it never says that across runs, the tool is broken.

## Budget

Est. $0.40-0.60 per run. Hard cap $5.

## Output

8-10 page co-branded PDF per `template.md`. Target wow: the stop-doing list with reasons; second wow: their real baseline numbers in the scoreboard.

## Operator gate (stricter than engine default)

This tool ships judgment; the operator edit pass is mandatory and should touch the diagnosis and the bet personally. Cap combined gift volume per week per funnel rules. If edit time exceeds 45 minutes, log what the rubric missed and fix the rubric, not just the report.

<!-- next-step:start -->
## Next Step

When this skill's work is done, close with **one** recommended next step and a one-line reason tied to what the user just finished. Don't list every option.

- **Next in `improve-business`:** `agency-receipts-audit`: Public-data check of what your agency actually delivered.
- **Run the whole path:** `improve-business`: Guided journey: diagnose and fix a plateaued business.
- **Goal changed, or not sure:** `start-here` reads the project's docs/ and picks the right skill.

If the recommended skill isn't installed, give the command: `npx skills add thegoodguysla/agent-skills/<slug> --global`
<!-- next-step:end -->
