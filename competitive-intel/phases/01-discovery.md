# Phase 1: Discovery

Goal: map the category and land on a final competitor set of 4-8 brands (client + provided competitors + recommended ones, never above the cap below).

## Steps

1. Read the client site homepage first (Phase 2 tooling) so queries reflect their actual positioning language, not assumptions.

2. Generate 3-5 targeted search queries that map the category. Mix these types:
   - Category + geography: "growth marketing agency Los Angeles"
   - Positioning space: "AI-native marketing agency"
   - Buyer-intent phrasing: "best [category] for [ICP]"
   - Offer-specific: "[primary offer] agency"
   Run each through web search. Note who appears repeatedly.

3. If DataForSEO is connected, run `dataforseo_labs_google_competitors_domain` on the client domain (limit 10, exclude_top_domains true). This surfaces SERP-overlap competitors. Note: for low-authority client domains this returns thin or empty results. That is itself a finding (client has no organic footprint). Do not treat it as an error.

4. Optionally run `serp_organic_live_advanced` on the single best category query to see who actually owns page one.

5. Build the recommendation list. A competitor qualifies when it targets the same buyer with a similar promise, not merely the same service. Prioritize brands trying to own the same positioning space (same adjectives, same ICP, same offer shape).

## Output

A table: brand, URL, source (provided / search / DataForSEO), one-line rationale ("competes for X positioning with Y ICP"). Recommend up to 3-5 beyond any provided, only as many as fit under the cap (LITE: 5 competitors in all; FULL: 7). With 5 provided on LITE, recommend none and note who else you would have added. Flag one as "top competitor" (closest positioning + strongest visible traction). The top competitor is used for the Phase 3 keyword gap.

## Judgment rules

- Exclude marketplaces, directories, and publications unless the client is one.
- Exclude enterprise giants when the client is an SMB player; the report is about winnable territory.
- Cap the final set at 6 brands total for LITE (client + 5), 8 for FULL. More brands dilutes the story and burns budget.
