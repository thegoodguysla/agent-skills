---
name: ai-visibility-report
description: The Good Guys AI Brand Visibility Report. Use when asked to run an AI visibility report, AI search audit, LLM visibility check, or "does ChatGPT recommend this brand" analysis. Takes a brand name, URL, product description, and optional buying questions. Produces a co-branded PDF showing whether AI assistants recommend the brand or its competitors when buyers ask, with a Share of AI Answer metric, citation-source map, and ranked fixes. Uses DataForSEO AI Optimization endpoints.
license: MIT
metadata:
  last_verified: "2026-12-30"  # tools, endpoints and model names re-checked on this date
  author: The Good Guys (thegoodguys.la)
  version: "1.0.0"
---

# AI Brand Visibility Report

Answers one question with evidence: when this brand's buyers ask AI who to buy from, is the brand the answer? Production rules (intake, co-branding, PDF, delivery, QA, hooks) live in `engine.md` and are mandatory. Methodology detail in `methodology.md`. Output structure in `template.md`.

## Inputs

Engine intake plus: 3-5 buying questions their customers actually ask (optional; generate defaults from category), 1-3 known competitors (optional; discover if absent).

## Workflow

### Phase 1: Prompt set
Scrape the client homepage (capture positioning quote, logo, brand color per engine). Build 10-15 buying prompts across four types: category recommendation ("best [category] for [ICP]"), problem-first ("how do I solve [problem their product solves]"), comparison ("[client] vs [competitor]" and "[competitor] alternatives"), and trust ("is [client] legit / worth it"). Use their language, not marketing-speak. If the user supplied questions, include them verbatim.

### Phase 2: Mention baseline (cheap, run first)
`ai_opt_llm_ment_search` with target domain = client, then competitors, platform chat_gpt. This returns buyer questions with full AI answers, cited sources, and DataForSEO's estimated ai_search_volume with monthly trend (an estimate, not a count of logged chats). Read per item: `question`, `answer`, `sources[].domain`, `ai_search_volume`, `monthly_searches`. This is demand evidence: which questions are asked in this category, at what estimated volume, and who appears. Also run `ai_opt_llm_ment_top_domains` for the category keyword to map who dominates AI answers, and `ai_opt_llm_ment_agg_metrics` for aggregate mention counts per brand. Note: small brands often return zero mentions; that IS the finding, report it as "not yet visible in tracked AI conversations", never as an error.

### Phase 3: Live sampling
`ai_optimization_llm_response` on the 10-15 prompts. MVP model set: `gpt-5.5` (chat_gpt) with web_search true, plus one second model (perplexity default sonar model, or gemini) for contrast. Sample each prompt 3x (temperature default). Read: response text and any cited sources. Record per sample: client mentioned yes/no (exact brand name; only when another company shares the name, confirm with the domain, founder or category), competitors mentioned (which), position in answer (named first / listed / absent), sources cited.

### Phase 4: Scoring and citation map
Compute the headline Share of AI Answer per brand only from prompts that name no brand (category and problem-first): mentions / samples, as a percentage with the sample count visible. Comparison and trust prompts already name the client, so they would inflate its share; report their results separately. Never report a single-run result as fact. Build the citation-source map: which domains the models cited across all samples and mention data; classify each as winnable (listicles, review sites, communities the client could appear in), owned (client's own content), or structural (Wikipedia, news). The map is the strategy: brands win AI answers by living in the cited sources.

### Phase 5: Synthesis
Diagnose WHY winners win (their presence in cited sources, structured comparison content, review footprint). Produce 5 fixes ranked by effort-to-impact: typically 2 content plays (create the comparison/listicle content models cite), 1 citation play (get into the top 2 winnable sources), 1 structural play (schema, docs, pricing page clarity), 1 measurement play (re-test cadence). Apply the engine closing block: the honest read (fixes 1-3 are DIY), the one hard thing (usually: sustained citation engineering is a system, not a task), the door.

## Budget

Mentions endpoints can cost about $0.10 per call plus a fraction of a cent per returned row (use a response cost field if one is present, otherwise estimate from DataForSEO's published pricing; cap `limit`); llm_response is the cost driver (est. $0.01-0.05 per sample; 10-15 prompts x 3 samples x 2 models = 60-90 calls). Keep total under $3.00 estimated; if sampling would exceed it, cut to 10 prompts x 3 x 1 model and say so in methodology. Hard cap $5. Log estimated spend per engine rules.

## Output

7-9 page co-branded PDF per `template.md`. Target wow: the verbatim quote block where a model recommends the competitor by name in answer to the client's own buyers' question, with the question's monthly AI search volume next to it.

## Tool-specific QA (beyond engine gate)

- Every share metric shows its sample count (e.g., "4 of 15 samples").
- Methodology page states models, dates, sample counts, and the variability caveat.
- At least one REAL user question from mention data appears with its ai_search_volume.
- Zero-mention results framed as opportunity with the demand numbers, not as shaming.

<!-- next-step:start -->
## Next Step

When this skill's work is done, close with **one** recommended next step and a one-line reason tied to what the user just finished. Don't list every option.

- **Next in `get-recommended-by-ai`:** `storybrand-messaging`: Clear brand messaging using story structure.
- **Next in `grow-business`:** `competitive-intel`: A data-backed competitive report: positioning, search, authority, design.
- **Run the whole path:** `get-recommended-by-ai`: Guided journey: from invisible to named and cited by AI assistants.
- **Goal changed, or not sure:** `start-here` reads the project's docs/ and picks the right skill.

If the recommended skill isn't installed, give the command: `npx skills add thegoodguysla/agent-skills/<slug> --global`
<!-- next-step:end -->
