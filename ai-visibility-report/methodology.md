# Methodology: Share of AI Answer

## The metric
Share of AI Answer = (samples where the brand is mentioned as a recommendation or answer) / (total samples), counted only over unbranded prompts (category and problem-first; comparison and trust prompts name the client and are reported separately), per brand, expressed as a percentage with sample count. "Mentioned" requires the brand named in the answer body as a relevant option; appearing only in a footnote source link counts separately as "cited, not recommended".

## Sampling rules
- Minimum 3 samples per prompt per model. Never fewer.
- Report ranges when samples disagree ("appeared in 1-2 of 3 runs" = unstable presence, say so).
- Prompts are fixed before sampling and reported verbatim in the appendix. No prompt shopping after results.
- Models and dates always disclosed. Answers change between model versions and weeks; the report states this plainly and offers the re-test cadence as fix #5.

## Position weighting
The headline Share of AI Answer is unweighted (the formula above), so every report gives one number. Position is reported beside it, not inside it: note for each mention whether the brand was named first or singly, or listed among 5+ options. Absent = zero. "Mentioned negatively" is reported separately and never buried.

## Data layers and what each proves
1. Mention data (`llm_ment_search`: questions with AI answers and DataForSEO's ai_search_volume estimate): indicates DEMAND (an estimate of how often this is asked) and shows PRESENCE (who appears today). Never call these logged user chats.
2. Live samples (`llm_response`): proves the CURRENT answer for the client's exact buying prompts.
3. Citation map (sources across both layers): proves the MECHANISM (models recommend whoever the cited sources recommend).

## Variability caveat (verbatim in every report)
"AI answers are probabilistic and change across runs, models, and weeks. Every number here is a sampled measurement with its sample size shown, not a permanent fact. Treat this as a photograph, not a portrait."

## Honesty rules
- Zero mentions = "not yet visible in tracked AI conversations", paired with the category's demand volumes (the opportunity framing, which is also the true framing).
- Never imply we can guarantee AI placement. Fixes increase citation probability; the report says exactly that.
