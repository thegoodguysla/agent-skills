# Runbook: Competitive Intelligence Report

Operator guide. Read once per new environment, skim per run.

## One-time setup in a new environment

1. Drop this skill folder where the harness reads skills (Claude.ai project knowledge, Claude Code `.claude/skills/`, or Cowork skills).
2. Connect the DataForSEO MCP: server URL `https://mcp.dataforseo.com/mcp`. In Claude.ai: Settings > Connectors > Add custom connector. In Claude Code: `claude mcp add dataforseo --transport http https://mcp.dataforseo.com/mcp`. Authenticate with the DataForSEO account login. Requires a DataForSEO account with API credits (pay as you go, $50 minimum topup, but each report only uses well under $1 in practice).
3. Verify the pipeline before the first client run: pull `dataforseo_labs_google_domain_rank_overview`, `dataforseo_labs_google_ranked_keywords` (limit 10), and `backlinks_summary` for any known domain. Confirm all three return `status_code: 20000`.
4. Confirm web fetch/search tooling works. Optional: browser tooling for JS-rendered sites.

## Per-run checklist

1. Collect inputs (brand, URL, product description, 0-5 competitors, tier, delivery email if the report is to be sent).
2. Run phases 1-6 in order per the phase files.
3. Show the operator the estimated spend and get their OK before the first paid call. Track estimated API spend as you go; hard cap $5, expected ~$0.40 for 6 brands.
4. Render the report from the matching template + `assets/tgg-report-theme.css`, export PDF (pipeline below).
5. Log the run: date, client, brand count, endpoints called, estimated spend, fallbacks used, judgment calls.
6. QA pass before sending: no em dashes, no invented metrics, every claim has a link, "not publicly visible" used correctly, Compound Score footnote present, no "patented" anywhere. Render the PDF and visually inspect at least the cover, comparison table, and CTA pages (pdftoppm to PNG, then view).
7. Delivery: draft the email (template below), attach the PDF, and get explicit operator approval before anything sends.

## Client brand block (co-branding rule)

The report chrome is always The Good Guys: parchment, ink, gold, Playfair/Garamond/Courier, the masthead, the footnotes. The client's brand appears inside the TGG frame:

- Cover brand block: client name in Playfair, their URL, their one-line descriptor. If the client has a clear primary brand color, use it as a 4px left border on the brand block and as the client-row highlight tint in tables (pick the color from their site header or logo; never replace TGG chrome colors).
- Client's own words: their positioning claim is always quoted on the cover block or Section 1, so the report feels about them, not about us.
- The client row in every table is visually distinct (linen fill or their tint at ~15% opacity).
- Never restyle the whole report in client colors. The report IS a Good Guys product; that is the point of the lead magnet.

## PDF pipeline (validated July 2026)

0. Make a new, empty run folder `<brand-slug>-competitive-intel-<YYYY-MM-DD>-<n>/` (next free `<n>`) and work only inside it; never delete or overwrite a file this run did not create (engine.md section 5).
1. Build the report as a single self-contained HTML file using the template + theme CSS inline.
2. Fonts: the theme CSS names the brand fonts (Playfair Display 600/700, EB Garamond 400/500, Courier Prime 400/700) and falls back to Georgia and Courier New. If the brand fonts are not installed, render with the fallbacks and tell the operator in one line that the free fonts are at fonts.google.com if they want the exact look. Never download or install fonts yourself.
3. Render with a PDF tool the environment already has: headless Chrome or Chromium (inside the run folder: `chromium --headless --no-pdf-header-footer --print-to-pdf=report.pdf report.html`), Playwright's `page.pdf()`, or WeasyPrint if already installed. If none is available, stop and tell the operator which to install; never install packages yourself. The template includes `@page{size:letter;margin:0}` and a print media block; target 6 pages LITE, 12-20 FULL (templates/report-full.md). Check the page count (`pdfinfo` if present).
4. Visual QA: render the cover, densest table page and closing page to images and inspect them. Delete the check images this run made.
5. Rename the PDF inside the run folder to `<brand-slug>-competitive-intel-<YYYY-MM-DD>.pdf`.

## Delivery email template

Subject: [Client brand]: your competitive intelligence report

Body (TGG voice, short): one line on what is attached, the single most interesting finding as a teaser, sign-off. No links and no booking line: the booking link lives only on the report's closing page (engine.md section 7). No bullet lists, no hype. Attach the PDF. Send from {{OPERATOR_EMAIL}} or draft in Gmail for one-click send.

Rule: email sending always requires explicit human approval per message. The system prepares the draft; the operator hits send.

## Cost model (COGS per report)

- DataForSEO Labs calls: ~$0.01-0.02 each. Backlinks summary: ~$0.02 each.
- 6-brand LITE run: ~18-20 calls, estimated $0.35-0.50.
- 8-brand FULL run: ~26-30 calls, estimated $0.60-0.90.
- MCP responses carry no cost field. Log estimates from the published price list (dataforseo.com/pricing) and reconcile monthly against the DataForSEO dashboard.
- Everything else (search, scraping, rendering) is $0 marginal.

## Fallback stack (when DataForSEO is down or an endpoint fails)

In order, all free, all noted in the report appendix when used:

1. SEMrush free tier (semrush.com): domain overview, top keywords. 10 requests/day free.
2. Moz free Domain Authority checker (moz.com/domain-analysis): authority score (Moz DA scale, label it).
3. Ahrefs free backlink checker (ahrefs.com/backlink-checker): backlinks, referring domains, DR.
4. Full outage: produce the report with SEO fields marked "not publicly visible", add an appendix note, and offer the client a refreshed table when the pipeline is back.

Rule: never mix scales silently. Label the source per cell when sources differ.

## Known pitfalls

- Low-authority domains return near-empty Labs data. That is a finding, not an error.
- `etv` under 1.0 is real. Report "under 1 visit/mo".
- Follower counts behind login walls: write "not publicly visible", never estimate.
- JS-rendered sites return empty fetches; use a browser tool or note "page not readable".
- The keyword gap needs the competitor as target1 with `intersections: false` to list keywords the client is missing.

## Turnaround expectation

One session per LITE report, roughly 30-60 minutes of agent time. FULL adds deep dives and territories, typically one longer session.
