---
name: start-here
description: 'The front door to The Good Guys skill library. Reads what the project already has, asks at most three questions, then picks the one journey or skill that fits the goal and says exactly how to start it, plus what comes after. Use when the user just installed the library, asks "where do I start", "which skill should I use", "what should I do next", "help me pick", describes a goal without naming a skill, or switches goals mid-project. Also use when a journey or skill has finished and the user asks what is next.'
license: MIT
metadata:
  last_verified: "2026-12-30"  # tools, endpoints and model names re-checked on this date
  author: The Good Guys (thegoodguys.la)
  version: "1.0.0"
---

# Start Here

A library of 78 skills is only useful if the agent reaches for the right one at the right moment.
This skill is the router: it works out what the user is trying to get done, checks what already
exists in the project, and recommends **one** next move with a reason. It never dumps the catalog
on the user.

## Core Principle

**One goal, one recommendation, one reason.** People install a library to get an outcome, not to
browse. Pick the single best entry point, say why in a sentence tied to their situation, and name
what comes after it so they can see the path. Offer at most one alternative.

## How to Route

Work through these steps in order. Stop as soon as one gives a confident answer.

1. **Resume before you route.** Look in the project's `docs/` folder for a journey tracker
   (`docs/*-PLAN.md`, for example `CREATE-WEBSITE-PLAN.md`). If one exists, summarize where it
   stands in two lines and recommend resuming that journey at its next open phase. A journey in
   progress beats a new one unless the user says their goal changed.
2. **Read the evidence.** Note which artifacts exist: `POSITIONING.md`, `CUSTOMER.md`,
   `MARKETING.md`, `WEBSITE.md`, `DESIGN.md`, `AI-SEARCH.md`, `EXPERIMENTS.md`, `PRODUCT.md`,
   `ARCHITECTURE.md`. Use the State Signals table to infer what is done and what is missing.
3. **Ask only what you can't infer.** At most three questions, each with options:
   - What are you working on? (a business or offer, a website, an app or product, a codebase)
   - What stage is it at? (starting from nothing, it exists but underperforms, it works and you
     want more of it)
   - What does success look like in 30 days? (one sentence)
   If the user's first message already answers these, ask nothing.
4. **Pick from the Goal Router.** Object plus stage gives a journey. A narrow, named need ("my
   headline is weak", "price this", "review my code") gives a single skill from the Skill Index.
   Prefer a journey when the goal spans more than two skills; prefer a single skill when the user
   wants one answer today.
5. **Recommend, in this shape:**
   - **Start with:** `<slug>`: what it will do for them, in one sentence tied to their goal.
   - **Why this first:** one line (what it unblocks, or what is missing in docs/).
   - **Then:** the skill or journey that usually follows.
   - **Install if needed:** `npx skills add thegoodguysla/agent-skills/<slug> --global`
   Then ask: "Want me to start it now?" On yes, load that skill and follow it.
6. **Keep installs lean.** If the user installed only this skill, recommend installing only the
   chosen journey plus the skills its phases name, not the whole library. Fewer skills means the
   agent picks the right one more often.

## Goal Router

| Working on | Starting from nothing | Exists, underperforms | Works, want more |
|---|---|---|---|
| **Business or offer** | `create-business` | `improve-business` | `grow-business` |
| **Website or landing page** | `create-website` | `improve-website` | `grow-website` |
| **App or product** | `create-app` | `improve-app` | `grow-app` |

Deep dives, when the goal is narrower than a whole journey:

| The user says | Recommend |
|---|---|
| "ChatGPT / AI doesn't mention us", "AI search", "GEO", "AEO" | `get-recommended-by-ai` |
| "people visit but don't buy / sign up", "fix this funnel" | `conversion-optimization` |
| "this code is hard to change", "clean this up" | `improve-code-quality` |
| "we keep paying for old shortcuts", "tech debt" | `remove-technical-debt` |
| "how should we structure this system" | `design-code-architecture` |
| "it's slow / falls over at scale" | `architecture-optimization` |
| "is my agency delivering?" | `agency-receipts-audit` |
| "what should I do first as the new growth lead?" | `first-90-days-plan` |
| "how do we compare to competitors?" | `competitive-intel` |

## State Signals

| What you find in docs/ | What it means | Usually next |
|---|---|---|
| Nothing | Fresh start | Ask the three questions |
| `POSITIONING.md` but no `WEBSITE.md` | Message settled, no site plan | `create-website` (lighten phases 1 and 2) |
| `WEBSITE.md` and `DESIGN.md`, no `AI-SEARCH.md` | Site built, not tuned for AI search | `get-recommended-by-ai` |
| `AI-SEARCH.md` with unfinished phases | AI search journey in progress | `get-recommended-by-ai` (it resumes from the file) |
| `AI-SEARCH.md`, all phases done | AI search work in place | `ai-answer-check` to measure, then `grow-website` |
| `EXPERIMENTS.md` with open tests | Conversion work in flight | `conversion-optimization` |
| `PRODUCT.md`, no `CUSTOMER.md` | Building before knowing the job | `jobs-to-be-done`, then `mom-test` |
| A finished `*-PLAN.md` (all phases done) | Journey complete | The journey's own Next Step section |

## Rules

1. **Never list the whole catalog.** If the user asks "what's in here", give the nine-cell router
   and the deep dives, then ask what they are working on.
2. **Never recommend two journeys at once.** Finish or pause one first.
3. **Name the cost.** Say roughly how long the recommended move takes (one sitting, a few
   sessions) so the user can decide.
4. **Respect what exists.** If docs/ shows the work is done, don't send the user back through it.
5. **When unsure between two, pick the one that produces evidence sooner** (a measurement, a
   shipped page, a customer conversation) and say so.

<!-- skill-index:start -->
## Skill Index

Use this when the need is narrow and named. Journeys are in the Goal Router above.

**AI Search**: Get found, named and cited by Google, ChatGPT, Perplexity and AI Overviews.

- `ai-answer-check`: Weekly share of AI answers, who gets named instead, and what they cite
- `ai-citation-backlinks`: Get listed in the exact sources AI engines cite for your buyers
- `ai-prompt-research`: The questions your buyers ask AI, scored by how winnable they are
- `ai-visibility-report`: Does ChatGPT recommend you or a competitor? A scored, sourced report
- `content-fact-check`: Catch invented stats, dead links and unproven claims before you publish
- `directory-blitz`: Dozens of directory listings in one sitting, from one fact kit
- `seo-geo-content`: Pages built to rank on Google and get quoted by AI assistants

**Marketing**: Messages people remember, repeat and act on.

- `contagious`: Word-of-mouth and virality using the STEPPS framework
- `made-to-stick`: SUCCESs framework for creating memorable messaging
- `obviously-awesome`: Product positioning: competitive alternatives, unique value, target customers, market category
- `one-page-marketing`: End-to-end marketing plan: 9-square grid from prospect to raving fan
- `scorecard-marketing`: Quiz/assessment funnel lead generation
- `storybrand-messaging`: Clear brand messaging using story structure

**Sales**: Offers, persuasion, pipeline and pricing.

- `cro-methodology`: Conversion rate optimization methodology
- `hundred-million-offers`: Grand Slam Offer creation: Value Equation, pricing, bonuses, guarantees, scarcity
- `influence-psychology`: Persuasion science and ethical influence principles
- `monetizing-innovation`: Price-before-product: willingness-to-pay research, packaging, monetization models
- `negotiation`: Tactical negotiation framework for high-stakes conversations
- `predictable-revenue`: Outbound sales process and Cold Calling 2.0 methodology

**Design & UX**: Interfaces and websites that look agency-made and feel effortless.

- `design-everyday-things`: Foundational design principles: affordances, signifiers, feedback
- `ios-hig-design`: Native iOS app design guidelines
- `lean-ux`: Hypothesis-driven UX design with rapid experiments
- `microinteractions`: Design triggers, rules, feedback, loops and modes for interaction polish
- `refactoring-ui`: Practical UI design system
- `steve-jobs-design-review`: Jobs-style design reviews: ruthless simplicity, focus, demo culture, binary verdicts
- `top-design`: Award-winning 10/10 web design matching elite agencies
- `ux-heuristics`: Usability evaluation and principles
- `web-typography`: Web typography principles and implementation
- `website-builder`: Brief to agency-grade site: message first, GSAP motion, browser-tested

**Product**: Find the job, test the idea, build what sticks.

- `37signals-way`: Build less, shape work, ship in six-week cycles with small autonomous teams
- `continuous-discovery`: Weekly customer touchpoints using Opportunity Solution Trees
- `design-sprint`: 5-day process for validating ideas through prototyping and testing
- `hooked-ux`: Habit-forming product design
- `improve-retention`: Behavior design for user retention using B=MAP
- `inspired-product`: Empowered product teams with discovery and delivery dual-track
- `jobs-to-be-done`: JTBD framework for product innovation
- `lean-analytics`: One Metric That Matters, metrics by business model and stage, benchmarks
- `lean-startup`: Build-Measure-Learn methodology for startups and new products
- `mom-test`: Customer interview framework: talk about their life, not your idea

**Strategy**: Diagnose the challenge, pick the market, beat the field.

- `agency-receipts-audit`: Public-data check of what your agency actually delivered
- `blue-ocean-strategy`: Create uncontested market space with value innovation
- `cold-start-problem`: Network effects: atomic networks, the hard side, tipping points, escape velocity
- `competitive-intel`: A data-backed competitive report: positioning, search, authority, design
- `crossing-the-chasm`: Technology adoption lifecycle and go-to-market for tech products
- `first-90-days-plan`: What a senior growth lead would do first, and what to stop
- `good-strategy-bad-strategy`: Strategy kernels: diagnosis, guiding policy, coherent action — and bad-strategy detection

**Team**: Run the business and the people who run it.

- `drive-motivation`: Intrinsic motivation science: Autonomy, Mastery, Purpose
- `high-output-management`: Managerial leverage, one-on-ones, OKRs, task-relevant maturity
- `team-topologies`: Four team types, three interaction modes, Conway's law, team cognitive load
- `traction-eos`: Entrepreneurial Operating System for running a business

**Code**: Readable, changeable code, and agents that write it well.

- `clean-code`: Readable, maintainable code through naming, small functions, and clean error handling
- `harness-audit`: Audit and harden a repo's AI coding agent harness across the 6 Factory Stations and Autonomy Ladder (L0–L5)
- `pragmatic-programmer`: Meta-principles: DRY, orthogonality, tracer bullets, design by contract
- `refactoring-patterns`: Named refactoring transformations to improve code structure safely
- `software-design-philosophy`: Managing complexity through deep modules and information hiding
- `technical-documentation`: Audit, write, and improve developer docs: reader fit, procedures, code samples, API reference, changelogs
- `working-with-legacy-code`: Safely change untested code: seams, characterization tests, sprout/wrap, dependency breaking

**Architecture**: Systems that scale, survive production and stay fast.

- `clean-architecture`: The Dependency Rule: dependencies point inward from frameworks to entities
- `ddia-systems`: Data system design: storage engines, replication, partitioning, consistency
- `domain-driven-design`: Model software around business domains with bounded contexts and aggregates
- `high-perf-browser`: Web performance: network protocols, resource loading, browser rendering
- `release-it`: Production-ready systems: circuit breakers, bulkheads, timeouts, retry logic
- `system-design`: Scalable distributed systems: load balancing, caching, database scaling
<!-- skill-index:end -->

## Next Step

When the routed skill or journey finishes, its own **Next Step** section names what usually
follows. If the user is lost again, or their goal changes, come back here.
