# Phase 3: SEO / Authority (DataForSEO MCP)

Goal: hard numbers per brand. Budget cap: $5 per report, tracked as you go.

## Tool calls per brand (client + each competitor)

All Labs calls: location_name "United States", language_code "en" unless the client sells elsewhere.

1. `dataforseo_labs_google_domain_rank_overview` with target = bare domain (no https, no www)
   - Read: `items[0].metrics.organic.etv` (est. monthly organic traffic), `items[0].metrics.organic.count` (ranked keyword count), position buckets `pos_1`, `pos_2_3`, `pos_4_10` (top-10 count = `pos_1` + `pos_2_3` + `pos_4_10`; there is no `pos_1_10` key)
   - Est. cost: ~$0.01
2. `dataforseo_labs_google_ranked_keywords` with target = bare domain, limit 10
   - Read per item: `keyword_data.keyword` , `keyword_data.keyword_info.search_volume`, `ranked_serp_element.serp_item.rank_group`, `ranked_serp_element.serp_item.url`
   - Report the top 5 by a mix of position and volume; pull 10 to choose from.
   - Est. cost: ~$0.01-0.02
3. `backlinks_summary` with target = bare domain
   - Read: `items[0].rank` (domain authority score, 0-1000), `items[0].backlinks`, `items[0].referring_domains`, `items[0].target_spam_score`
   - Est. cost: ~$0.02

## Keyword gap (once per report)

4. `dataforseo_labs_google_domain_intersection` with target1 = top competitor domain, target2 = client domain, intersections false, limit 20, order_by ["keyword_data.keyword_info.search_volume,desc"]
   - With intersections false and the competitor as target1, you get keywords the competitor ranks for and the client does not: the gap list.
   - Read per item: `keyword_data.keyword`, `keyword_data.keyword_info.search_volume`, `first_domain_serp_element.serp_item.rank_group`
   - Est. cost: ~$0.02-0.05

## Budget math

Per brand ~$0.05. A 6-brand report: ~$0.30 + gap ~$0.05 + discovery calls ~$0.05 = roughly $0.40 estimated. The MCP responses do not return a cost field, so log estimates from DataForSEO's published pricing and reconcile against the DataForSEO dashboard after the run. If estimates ever approach $2.50 mid-run, stop adding brands.

## Response shape warnings (observed live, July 2026)

- Low-authority domains return sparse `metrics.organic` objects with only nonzero buckets present. Missing key means zero.
- `etv` is a float and can be under 1.0 (fractional visits/month). Report "under 1" rather than "0.06".
- `backlinks_summary` returns `rank` on a 0-1000 scale. Do not present it as Moz DA; label it "DataForSEO domain rank".
- Empty `items` array means the domain is unknown to the index: report "not enough data in index", not zero.

## Fallback stack (use when an endpoint fails or MCP is down; note the source in the appendix)

1. SEMrush free tier (semrush.com, free account): domain overview, top keywords
2. Moz free Domain Authority checker (moz.com/domain-analysis): authority score
3. Ahrefs free backlink checker (ahrefs.com/backlink-checker): backlinks, referring domains, DR
4. If all fail: mark the field "not publicly visible" and say the pipeline was degraded in the appendix.

Never mix scales silently. If one brand has DataForSEO rank and another has Moz DA, put them in the same table only with the source labeled per cell.
