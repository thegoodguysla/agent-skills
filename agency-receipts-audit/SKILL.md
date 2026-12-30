---
name: agency-receipts-audit
description: The Good Guys Agency Receipts Audit. Use when asked to audit an agency's performance, get a second opinion on marketing agency results, prepare for an agency renewal review, or check what public data says an agency delivered. Takes a brand name, URL, agency start date, and what the agency was hired for. Produces a co-branded PDF with before/after public-data trends, a per-area scorecard, and neutral questions to ask at the agency review. Never names or attacks the agency.
license: MIT
metadata:
  last_verified: "2026-12-30"  # tools, endpoints and model names re-checked on this date
  author: The Good Guys (thegoodguys.la)
  version: "1.0.0"
---

# Agency Receipts Audit

A public-data second opinion on what an agency engagement visibly produced, framed as preparation for the client's renewal review. The wedge works through fairness: this tool must be usable by a founder whose agency is doing WELL, and the report must be able to say so. Engine rules mandatory (`engine.md`). Fairness rules in `fairness-rules.md` and they override everything. Output in `template.md`.

## Inputs

Engine intake plus: agency engagement start month/year, what the agency was hired for (SEO / content / paid / social / full-service; pick all that apply), monthly fee band (optional, never printed), renewal date if known.

## Workflow

### Phase 1: Baseline and trends
Scrape client site (positioning, logo, brand color, blog). Pull `dataforseo_labs_google_historical_rank_overview` with `date_from` set to at least 6 months before the engagement start (the endpoint otherwise returns only the last 6 months, which loses the 'before' period for older engagements). It returns month-by-month etv, keyword count and position buckets (validated shape July 2026). Mark the engagement start month on every trend. Pull `backlinks_timeseries_summary` for referring-domain growth over the same window, and current `backlinks_summary` for quality signals (spam score, nofollow share, link locations; footer-link farms are a classic receipt). Pull ranked keywords (limit 10) for what the engagement actually ranks today.

### Phase 2: Shipped-work census
Only for hired-for areas. Content: count dated posts per month across the engagement window from the blog index; compute cadence before/after start where visible. SEO: net change in top-10 keywords since start (historical buckets show net change only, not gains and losses separately), site health basics (on_page instant page). Paid (only if hired for it): Meta Ad Library check for active ads and creative refresh recency; if the library shows nothing, write "no active Meta ads visible" and move on. Social (only if hired for it): posting recency on linked profiles; counts only when publicly visible.

### Phase 3: Scorecard
Per hired-for area, one of three grades with evidence: **Working** (clear positive trend attributable to the window), **Unclear** (public data cannot see this area well; say so, this grade is not a euphemism for failing), **Not moving** (flat or negative trend across the window). Never grade areas they didn't hire the agency for. Every grade gets its chart or count.

### Phase 4: The review questions
Translate each finding into a neutral question for the renewal meeting (6-10 total). Pattern: "The public data shows [fact]. Ask: [question that a good agency can answer well]." Examples: "Referring domains grew from 41 to 44 over 11 months. Ask: which links did we build, and what was the strategy behind them?" The questions must be answerable-by-a-good-agency; gotcha questions violate fairness rules.

### Phase 5: What good looks like + closing
One benchmark page: category-normal cadence, link velocity, and trend shape for a healthy engagement at their stage (from category pulls, sourced). Engine closing block; this tool's one hard thing is usually: "Whatever you decide at the review, someone senior should own the scoreboard the agency reports against." The door line includes the both-ways promise: "If the review goes well, you got better questions for free."

## Budget

Est. $0.50-0.80 per run. Hard cap $5.

## Output

7-page co-branded PDF per `template.md`. Target wow: the trend chart with "agency started here" marked, whichever direction it points.

## Tool-specific QA (beyond engine gate)

- Fairness rules pass (see file): limits-of-public-data note present and prominent, no agency name anywhere, at least one alternative explanation offered for the worst trend, "Unclear" used honestly.
- Every question is answerable-by-a-good-agency.
- Mandatory operator tone pass before delivery; this is the most reputationally sensitive tool in the library.

<!-- next-step:start -->
## Next Step

When this skill's work is done, close with **one** recommended next step and a one-line reason tied to what the user just finished. Don't list every option.

- **Run the whole path:** `improve-business`: Guided journey: diagnose and fix a plateaued business.
- **Goal changed, or not sure:** `start-here` reads the project's docs/ and picks the right skill.

If the recommended skill isn't installed, give the command: `npx skills add thegoodguysla/agent-skills/<slug> --global`
<!-- next-step:end -->
