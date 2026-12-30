---
name: get-recommended-by-ai
description: 'Guided journey from "ChatGPT never mentions us" to a brand that AI assistants name and cite for its buyers'' questions. Orchestrates eight skills phase by phase - ai-visibility-report, storybrand-messaging, ai-prompt-research, seo-geo-content, content-fact-check, ai-citation-backlinks, directory-blitz, ai-answer-check - asking the user at every decision point and recording results in docs/AI-SEARCH.md so the journey resumes across sessions. Use when someone asks "how do I get recommended by ChatGPT", "AEO strategy", "GEO strategy", "show up in AI Overviews", or "AI search visibility plan".'
license: MIT
metadata:
  last_verified: "2026-12-30"  # tools, endpoints and model names re-checked on this date
  author: The Good Guys (thegoodguys.la)
  version: "1.0.0"
---

# Get recommended by AI

The journey The Good Guys runs for its own brand and its clients. A client found us because an AI
assistant recommended us; this is how we made that repeatable.

## Core principle

**AI assistants repeat what the web says most consistently about you, in the places they read.**
So: know where you stand, say one clear thing everywhere, answer the exact questions buyers ask,
get listed where the answers come from, and measure every week.

## Journey map

| Phase | Skill | Question it answers | Artifact |
|---|---|---|---|
| 1 | ai-visibility-report | Do AI assistants recommend us today, and who instead? | Creates docs/AI-SEARCH.md (GATE) |
| 2 | storybrand-messaging | Is there one clear sentence about us that AI can repeat? | Extends docs/POSITIONING.md |
| 3 | ai-prompt-research | Which buyer questions do we track? | Extends docs/AI-SEARCH.md |
| 4 | seo-geo-content + content-fact-check | Does each question have a page worth quoting? | Extends docs/AI-SEARCH.md |
| 5 | ai-citation-backlinks + directory-blitz | Are we in the sources AI cites? | Extends docs/AI-SEARCH.md |
| 6 | ai-answer-check | Is it working, week over week? | Extends docs/AI-SEARCH.md |

## Operating rules

1. **Resume first.** Read `docs/AI-SEARCH.md` before anything else. This journey keeps its own
   `## Journey Status` section there: one line per phase, `not started`, `in progress` or `done`,
   with the date. Other journeys write to the same file, so only that section says where this one
   stands. If the file or the section is missing, add the section with every phase `not started`
   and begin at Phase 1, even when other sections already exist. Otherwise summarize where the
   journey stands in 3 to 5 lines and ask which phase to enter. Update the section whenever a
   phase starts or ends.
2. **One decision at a time,** with options and a recommendation. Record every choice.
3. **Never invent** visibility numbers, reviews, clients or results. Show sample counts on every
   share of answer.
4. **Nothing goes out unapproved.** Outreach and content are drafts a person sends. Directory
   listings are submitted only after the owner approves the batch, its copy and any sign-ins.

## Phases

### Phase 1: Get the baseline (ai-visibility-report) (GATE)

**Purpose:** Know the truth before changing anything. **Invoke:** `ai-visibility-report` with the
brand, URL and top competitors. **Done when:** share of AI answer, cited sources and five ranked
fixes are in `docs/AI-SEARCH.md`, plus a crawler access check: `robots.txt` allows the AI
search crawlers (OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot, Googlebot, Bingbot), key pages
return 200 without JavaScript, and the sitemap lists them. A blocked crawler is fix number one.

### Phase 2: Say one clear thing (storybrand-messaging)

**Purpose:** Give AI one sentence to repeat. **Invoke:** `storybrand-messaging`, including its AI
layer that lists the exact text to change on every cited profile. **Done when:** the one-liner is
locked and the homepage, LinkedIn and top listings use it.

### Phase 3: Pick the questions (ai-prompt-research)

**Purpose:** Track 8 to 12 real buyer questions. **Done when:** the tracked set is saved and approved.

### Phase 4: Be the answer (seo-geo-content, content-fact-check)

**Purpose:** One quotable page per winnable question. **Done when:** each `easy_win` question has a
live, fact-checked page with an answer block and schema.

### Phase 5: Be where the answer comes from (ai-citation-backlinks, directory-blitz)

**Purpose:** Win the lists and directories the engines cite. **Done when:** the top 10 targets are
drafted and the first listing batch is live or submitted.

### Phase 6: Measure weekly (ai-answer-check)

**Purpose:** Turn AI visibility into a number you move. **Done when:** two weekly results exist and
the next action is chosen from the cited sources.

<!-- next-step:start -->
## Next Step

When this skill's work is done, close with **one** recommended next step and a one-line reason tied to what the user just finished. Don't list every option.

- **Usually next:** `grow-website`: AI now names you, so grow the rest of the funnel.
- **Goal changed, or not sure:** `start-here` reads the project's docs/ and picks the right skill.

If the recommended skill isn't installed, give the command: `npx skills add thegoodguysla/agent-skills/<slug> --global`
<!-- next-step:end -->
