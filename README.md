# The Good Guys Agent Skills

**79 free agent skills for Claude, Claude Code, Codex, Cursor and any agent that reads
`SKILL.md`.** 64 expert skills built on the best books in marketing, sales, design, product,
strategy and engineering, plus the AI search, website and reporting skills The Good Guys runs every
day, and 15 guided journeys that run them in order for you.

Browse the library: **https://thegoodguys.la/skills**

## Install

```bash
# Start here: one skill that reads your project and picks what to run
npx skills add thegoodguysla/agent-skills/start-here --global

# Everything
npx skills add thegoodguysla/agent-skills --all --global

# One skill
npx skills add thegoodguysla/agent-skills/storybrand-messaging --global
```

Claude Code plugin marketplace:

```bash
/plugin marketplace add thegoodguysla/agent-skills
/plugin install tgg-skills@tgg-agent-skills
```

Then ask in plain words, or name the skill: "Use website-builder to build my landing page."

## Not sure where to start?

Say "start here". The `start-here` skill reads your project's `docs/` folder, asks at most three
questions, and recommends one journey or skill with the reason and what comes after. Every skill
in the library also ends with a **Next Step**: when its work is done, your agent recommends the one
move that usually follows, so you are never left wondering what to run next. Install only what the
router recommends and your agent will pick the right skill more often.

## What's different here

- **AI search skills** you won't find in book libraries: find the questions buyers ask ChatGPT,
  check whether AI recommends you, write pages AI quotes, and get listed where the answers come from.
- **A website builder** for agency-grade sites: brief first, message first, GSAP-style motion,
  tested in a real browser.
- **Guided journeys with our phases woven in**: "Create a website" now ends with a real build and
  an AI-search-ready launch; "Grow a website" grows from Google and AI assistants, not just CRO.
- **Report skills** we use with clients: AI visibility, competitive intelligence, a first-90-days
  plan and an agency receipts audit.

## Guided journeys

| Journey | What it does | Built from |
|---|---|---|
| [architecture-optimization](https://thegoodguys.la/skills/architecture-optimization) | Guided journey: make a working codebase measurably faster and cleaner | Orchestrates 8 skills, from working-with-legacy-code to pragmatic-programmer |
| [conversion-optimization](https://thegoodguys.la/skills/conversion-optimization) | Guided journey: find, fix, and prove one leaking conversion flow | Orchestrates 6 skills, from lean-analytics to design-everyday-things |
| [create-app](https://thegoodguys.la/skills/create-app) | Guided journey: idea → validated, well-architected app | Orchestrates 10 skills, from lean-startup to software-design-philosophy |
| [create-business](https://thegoodguys.la/skills/create-business) (+TGG layer) | Guided journey: raw idea → validated, positioned, priced business | Orchestrates the frameworks, from jobs-to-be-done to crossing-the-chasm, plus The Good Guys phases, plus The Good Guys phases |
| [create-website](https://thegoodguys.la/skills/create-website) (+TGG layer) | Guided journey: blank page → high-converting website | Orchestrates the frameworks, from storybrand-messaging to steve-jobs-design-review, plus The Good Guys phases, plus The Good Guys phases |
| [design-code-architecture](https://thegoodguys.la/skills/design-code-architecture) | Guided journey: deliberate architecture for a new system | Orchestrates 8 skills, from clean-architecture to 37signals-way |
| [get-recommended-by-ai](https://thegoodguys.la/skills/get-recommended-by-ai) (TGG) | Guided journey: from invisible to named and cited by AI assistants | Orchestrates 8 skills, from ai-visibility-report to ai-answer-check |
| [grow-app](https://thegoodguys.la/skills/grow-app) | Guided journey: retention-first app growth | Orchestrates 8 skills, from hooked-ux to drive-motivation |
| [grow-business](https://thegoodguys.la/skills/grow-business) (+TGG layer) | Guided journey: build a repeatable growth engine | Orchestrates the frameworks, from one-page-marketing to negotiation, plus The Good Guys phases, plus The Good Guys phases |
| [grow-website](https://thegoodguys.la/skills/grow-website) (+TGG layer) | Guided journey: convert, capture, and compound website traffic | Orchestrates the frameworks, from cro-methodology to one-page-marketing, plus The Good Guys phases, plus The Good Guys phases |
| [improve-app](https://thegoodguys.la/skills/improve-app) | Guided journey: product, UX, copy, and in-app persuasion — fix what users feel | Orchestrates 9 skills, from jobs-to-be-done to steve-jobs-design-review |
| [improve-business](https://thegoodguys.la/skills/improve-business) (+TGG layer) | Guided journey: diagnose and fix a plateaued business | Orchestrates the frameworks, from good-strategy-bad-strategy to monetizing-innovation, plus The Good Guys phases, plus The Good Guys phases |
| [improve-code-quality](https://thegoodguys.la/skills/improve-code-quality) | Guided journey: vibe-coded prototype → production-ready code | Orchestrates 9 skills, from working-with-legacy-code to ddia-systems |
| [improve-website](https://thegoodguys.la/skills/improve-website) (+TGG layer) | Guided journey: diagnose, fix, and prove website improvements | Orchestrates the frameworks, from cro-methodology to design-everyday-things, plus The Good Guys phases, plus The Good Guys phases |
| [remove-technical-debt](https://thegoodguys.la/skills/remove-technical-debt) | Guided journey: pay down debt in place without stopping shipping | Orchestrates 8 skills, from working-with-legacy-code to domain-driven-design |

## AI Search

Get found, named and cited by Google, ChatGPT, Perplexity and AI Overviews.

| Skill | What it does | Based on |
|---|---|---|
| [ai-answer-check](https://thegoodguys.la/skills/ai-answer-check) (TGG) | Weekly share of AI answers, who gets named instead, and what they cite | The Good Guys weekly AI search engine |
| [ai-citation-backlinks](https://thegoodguys.la/skills/ai-citation-backlinks) (TGG) | Get listed in the exact sources AI engines cite for your buyers | The Good Guys AI search engine (adapted from OnVoyage AI's GTM engineer skills) |
| [ai-prompt-research](https://thegoodguys.la/skills/ai-prompt-research) (TGG) | The questions your buyers ask AI, scored by how winnable they are | The Good Guys weekly AI search engine (adapted from OnVoyage AI's GTM engineer skills) |
| [ai-visibility-report](https://thegoodguys.la/skills/ai-visibility-report) (TGG) | Does ChatGPT recommend you or a competitor? A scored, sourced report | The Good Guys AI visibility method, run on live ChatGPT and Perplexity answers |
| [content-fact-check](https://thegoodguys.la/skills/content-fact-check) (TGG) | Catch invented stats, dead links and unproven claims before you publish | The Good Guys content system (adapted from OnVoyage AI's GTM engineer skills) |
| [directory-blitz](https://thegoodguys.la/skills/directory-blitz) (TGG) | Dozens of directory listings in one sitting, from one fact kit | The Good Guys listing playbook |
| [seo-geo-content](https://thegoodguys.la/skills/seo-geo-content) (TGG) | Pages built to rank on Google and get quoted by AI assistants | The Good Guys content system (adapted from OnVoyage AI's GTM engineer skills) |

## Marketing

Messages people remember, repeat and act on.

| Skill | What it does | Based on |
|---|---|---|
| [contagious](https://thegoodguys.la/skills/contagious) | Word-of-mouth and virality using the STEPPS framework | [Jonah Berger](https://x.com/j1berger)'s [*"Contagious"*](https://www.amazon.com/Contagious-Things-Catch-Jonah-Berger/dp/1451686587) |
| [made-to-stick](https://thegoodguys.la/skills/made-to-stick) | SUCCESs framework for creating memorable messaging | [Chip Heath](https://x.com/chipheath) & Dan Heath's [*"Made to Stick"*](https://www.amazon.com/Made-Stick-Ideas-Survive-Others/dp/1400064287) |
| [obviously-awesome](https://thegoodguys.la/skills/obviously-awesome) | Product positioning: competitive alternatives, unique value, target customers, market category | [April Dunford](https://x.com/aprildunford)'s [*"Obviously Awesome"*](https://www.amazon.com/Obviously-Awesome-Product-Positioning-Customers/dp/1999023005) |
| [one-page-marketing](https://thegoodguys.la/skills/one-page-marketing) | End-to-end marketing plan: 9-square grid from prospect to raving fan | [Allan Dib](https://x.com/successwise)'s [*"The 1-Page Marketing Plan"*](https://www.amazon.com/1-Page-Marketing-Plan-Customers-Money/dp/1989025013) |
| [scorecard-marketing](https://thegoodguys.la/skills/scorecard-marketing) | Quiz/assessment funnel lead generation | [Daniel Priestley](https://x.com/DanielPriestley)'s [*"Scorecard Marketing"*](https://www.amazon.com/Scorecard-Marketing-four-step-playbook-getting/dp/1781337195) |
| [storybrand-messaging](https://thegoodguys.la/skills/storybrand-messaging) (+TGG layer) | Clear brand messaging using story structure | [Donald Miller](https://x.com/donlonemiller)'s [*"Building a StoryBrand"*](https://www.amazon.com/Building-StoryBrand-Clarify-Message-Customers/dp/0718033329) |

## Sales

Offers, persuasion, pipeline and pricing.

| Skill | What it does | Based on |
|---|---|---|
| [cro-methodology](https://thegoodguys.la/skills/cro-methodology) | Conversion rate optimization methodology | [Karl Blanks](https://www.karlblanks.com/) & [Ben Jesson](https://www.ben-jesson.co.uk/)'s [*"Making Websites Win"*](https://www.amazon.com/Making-Websites-Win-Customer-Centric-Methodology/dp/1544500513) |
| [hundred-million-offers](https://thegoodguys.la/skills/hundred-million-offers) | Grand Slam Offer creation: Value Equation, pricing, bonuses, guarantees, scarcity | [Alex Hormozi](https://x.com/AlexHormozi)'s [*"$100M Offers"*](https://www.amazon.com/100M-Offers-People-Cant-Refuse/dp/1737475731) |
| [influence-psychology](https://thegoodguys.la/skills/influence-psychology) | Persuasion science and ethical influence principles | [Robert Cialdini](https://x.com/RobertCialdini)'s [*"Influence: The Psychology of Persuasion"*](https://www.amazon.com/Influence-Psychology-Persuasion-Robert-Cialdini/dp/006124189X) |
| [monetizing-innovation](https://thegoodguys.la/skills/monetizing-innovation) | Price-before-product: willingness-to-pay research, packaging, monetization models | Madhavan Ramanujam & Georg Tacke's [*"Monetizing Innovation"*](https://www.amazon.com/Monetizing-Innovation-Companies-Design-Product/dp/1119240867) |
| [negotiation](https://thegoodguys.la/skills/negotiation) | Tactical negotiation framework for high-stakes conversations | [Chris Voss](https://x.com/VossNegotiation)'s [*"Never Split the Difference"*](https://www.amazon.com/Never-Split-Difference-Negotiating-Depended/dp/0062407805) |
| [predictable-revenue](https://thegoodguys.la/skills/predictable-revenue) | Outbound sales process and Cold Calling 2.0 methodology | [Aaron Ross](https://x.com/motoceo)'s [*"Predictable Revenue"*](https://www.amazon.com/Predictable-Revenue-Business-Practices-Salesforce-com/dp/0984380213) |

## Design & UX

Interfaces and websites that look agency-made and feel effortless.

| Skill | What it does | Based on |
|---|---|---|
| [design-everyday-things](https://thegoodguys.la/skills/design-everyday-things) | Foundational design principles: affordances, signifiers, feedback | [Don Norman](https://x.com/jabornik)'s [*"The Design of Everyday Things"*](https://www.amazon.com/Design-Everyday-Things-Revised-Expanded/dp/0465050654) |
| [ios-hig-design](https://thegoodguys.la/skills/ios-hig-design) | Native iOS app design guidelines | [Apple](https://x.com/Apple)'s [*Human Interface Guidelines*](https://developer.apple.com/design/human-interface-guidelines/) |
| [lean-ux](https://thegoodguys.la/skills/lean-ux) | Hypothesis-driven UX design with rapid experiments | [Jeff Gothelf](https://x.com/jboogie)'s [*"Lean UX"*](https://www.amazon.com/Lean-UX-Applying-Principles-Experience/dp/1098116305) |
| [microinteractions](https://thegoodguys.la/skills/microinteractions) | Design triggers, rules, feedback, loops and modes for interaction polish | [Dan Saffer](https://x.com/odannyboy)'s [*"Microinteractions"*](https://www.amazon.com/Microinteractions-Full-Color-Designing-Details/dp/1491945923) |
| [refactoring-ui](https://thegoodguys.la/skills/refactoring-ui) | Practical UI design system | [Adam Wathan](https://x.com/adamwathan) & [Steve Schoger](https://x.com/steveschoger)'s [*"Refactoring UI"*](https://www.refactoringui.com/) |
| [steve-jobs-design-review](https://thegoodguys.la/skills/steve-jobs-design-review) | Jobs-style design reviews: ruthless simplicity, focus, demo culture, binary verdicts | [Walter Isaacson](https://x.com/WalterIsaacson)'s [*"Steve Jobs"*](https://www.amazon.com/Steve-Jobs-Walter-Isaacson/dp/1451648537), [Ken Segall](https://x.com/ksegall)'s [*"Insanely Simple"*](https://www.amazon.com/Insanely-Simple-Obsession-Drives-Success/dp/1591846218) & [Ken Kocienda](https://x.com/kocienda)'s [*"Creative Selection"*](https://www.amazon.com/Creative-Selection-Inside-Apples-Process/dp/1250194466) |
| [top-design](https://thegoodguys.la/skills/top-design) | Award-winning 10/10 web design matching elite agencies | Techniques from Locomotive, Studio Freight, AREA 17, Awwwards winners |
| [ux-heuristics](https://thegoodguys.la/skills/ux-heuristics) | Usability evaluation and principles | [Steve Krug](https://x.com/skrug)'s [*"Don't Make Me Think"*](https://www.amazon.com/Dont-Make-Think-Revisited-Usability/dp/0321965515) & [Jakob Nielsen](https://x.com/nngroup)'s [10 Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) |
| [web-typography](https://thegoodguys.la/skills/web-typography) | Web typography principles and implementation | [Jason Santa Maria](https://x.com/jasonsantamaria)'s [*"On Web Typography"*](https://www.amazon.com/Web-Typography-Jason-Santa-Maria/dp/1937557065) |
| [website-builder](https://thegoodguys.la/skills/website-builder) (TGG) | Brief to agency-grade site: message first, GSAP motion, browser-tested | The Good Guys website build flow |

## Product

Find the job, test the idea, build what sticks.

| Skill | What it does | Based on |
|---|---|---|
| [37signals-way](https://thegoodguys.la/skills/37signals-way) | Build less, shape work, ship in six-week cycles with small autonomous teams | [Jason Fried](https://x.com/jasonfried) & [DHH](https://x.com/dhh)'s [*"Getting Real"*](https://www.amazon.com/Getting-Real-Smarter-Successful-Application/dp/0578012812), [*"Rework"*](https://www.amazon.com/Rework-Jason-Fried/dp/0307463745) & [Ryan Singer](https://x.com/rjs)'s [*"Shape Up"*](https://basecamp.com/shapeup) |
| [continuous-discovery](https://thegoodguys.la/skills/continuous-discovery) | Weekly customer touchpoints using Opportunity Solution Trees | [Teresa Torres](https://x.com/ttorres)'s [*"Continuous Discovery Habits"*](https://www.amazon.com/Continuous-Discovery-Habits-Discover-Products/dp/1736633309) |
| [design-sprint](https://thegoodguys.la/skills/design-sprint) | 5-day process for validating ideas through prototyping and testing | [Jake Knapp](https://x.com/jakek)'s [*"Sprint"*](https://www.amazon.com/Sprint-Solve-Problems-Test-Ideas/dp/150112174X) |
| [hooked-ux](https://thegoodguys.la/skills/hooked-ux) | Habit-forming product design | [Nir Eyal](https://x.com/naboreeyal)'s [*"Hooked"*](https://www.amazon.com/Hooked-How-Build-Habit-Forming-Products/dp/1591847788) |
| [improve-retention](https://thegoodguys.la/skills/improve-retention) | Behavior design for user retention using B=MAP | [BJ Fogg](https://x.com/bjfogg)'s [*"Tiny Habits"*](https://www.amazon.com/Tiny-Habits-Small-Changes-Everything/dp/0358003326) |
| [inspired-product](https://thegoodguys.la/skills/inspired-product) | Empowered product teams with discovery and delivery dual-track | [Marty Cagan](https://x.com/caborez)'s [*"Inspired"*](https://www.amazon.com/INSPIRED-Create-Tech-Products-Customers/dp/1119387507) |
| [jobs-to-be-done](https://thegoodguys.la/skills/jobs-to-be-done) | JTBD framework for product innovation | [Clayton Christensen](https://x.com/claychristensen)'s [*"Competing Against Luck"*](https://www.amazon.com/Competing-Against-Luck-Innovation-Customer/dp/0062435612) |
| [lean-analytics](https://thegoodguys.la/skills/lean-analytics) | One Metric That Matters, metrics by business model and stage, benchmarks | [Alistair Croll](https://x.com/acroll) & [Ben Yoskovitz](https://x.com/byosko)'s [*"Lean Analytics"*](https://www.amazon.com/Lean-Analytics-Better-Startup-Faster/dp/1449335675) |
| [lean-startup](https://thegoodguys.la/skills/lean-startup) | Build-Measure-Learn methodology for startups and new products | [Eric Ries](https://x.com/ericries)'s [*"The Lean Startup"*](https://www.amazon.com/Lean-Startup-Entrepreneurs-Continuous-Innovation/dp/0307887898) |
| [mom-test](https://thegoodguys.la/skills/mom-test) | Customer interview framework: talk about their life, not your idea | [Rob Fitzpatrick](https://x.com/robfitz)'s [*"The Mom Test"*](https://www.amazon.com/Mom-Test-customers-business-everyone/dp/1492180742) |

## Strategy

Diagnose the challenge, pick the market, beat the field.

| Skill | What it does | Based on |
|---|---|---|
| [agency-receipts-audit](https://thegoodguys.la/skills/agency-receipts-audit) (TGG) | Public-data check of what your agency actually delivered | The Good Guys fairness rules for agency reviews |
| [blue-ocean-strategy](https://thegoodguys.la/skills/blue-ocean-strategy) | Create uncontested market space with value innovation | W. Chan Kim & Renée Mauborgne's [*"Blue Ocean Strategy"*](https://www.amazon.com/Blue-Ocean-Strategy-Expanded-Uncontested/dp/1625274491) |
| [cold-start-problem](https://thegoodguys.la/skills/cold-start-problem) | Network effects: atomic networks, the hard side, tipping points, escape velocity | [Andrew Chen](https://x.com/andrewchen)'s [*"The Cold Start Problem"*](https://www.amazon.com/Cold-Start-Problem-Andrew-Chen/dp/0062969749) |
| [competitive-intel](https://thegoodguys.la/skills/competitive-intel) (TGG) | A data-backed competitive report: positioning, search, authority, design | The Good Guys Compound Score method |
| [crossing-the-chasm](https://thegoodguys.la/skills/crossing-the-chasm) | Technology adoption lifecycle and go-to-market for tech products | [Geoffrey Moore](https://x.com/geoffreyamoore)'s [*"Crossing the Chasm"*](https://www.amazon.com/Crossing-Chasm-3rd-Disruptive-Mainstream/dp/0062292986) |
| [first-90-days-plan](https://thegoodguys.la/skills/first-90-days-plan) (TGG) | What a senior growth lead would do first, and what to stop | The Good Guys growth judgment rubric |
| [good-strategy-bad-strategy](https://thegoodguys.la/skills/good-strategy-bad-strategy) | Strategy kernels: diagnosis, guiding policy, coherent action — and bad-strategy detection | Richard Rumelt's [*"Good Strategy Bad Strategy"*](https://www.amazon.com/Good-Strategy-Bad-Strategy-Difference/dp/0307886239) |
| [start-here](https://thegoodguys.la/skills/start-here) (TGG) | Not sure where to begin? Reads your project and picks the one skill or journey to run next | The Good Guys router: every skill and journey in the library, mapped to the goal it serves |

## Team

Run the business and the people who run it.

| Skill | What it does | Based on |
|---|---|---|
| [drive-motivation](https://thegoodguys.la/skills/drive-motivation) | Intrinsic motivation science: Autonomy, Mastery, Purpose | [Daniel Pink](https://x.com/DanielPink)'s [*"Drive"*](https://www.amazon.com/Drive-Surprising-Truth-About-Motivates/dp/1594484805) |
| [high-output-management](https://thegoodguys.la/skills/high-output-management) | Managerial leverage, one-on-ones, OKRs, task-relevant maturity | Andrew S. Grove's [*"High Output Management"*](https://www.amazon.com/High-Output-Management-Andrew-Grove/dp/0679762884) |
| [team-topologies](https://thegoodguys.la/skills/team-topologies) | Four team types, three interaction modes, Conway's law, team cognitive load | [Matthew Skelton](https://x.com/matthewpskelton) & [Manuel Pais](https://x.com/manupaisable)'s [*"Team Topologies"*](https://www.amazon.com/Team-Topologies-Organizing-Business-Technology/dp/1942788819) |
| [traction-eos](https://thegoodguys.la/skills/traction-eos) | Entrepreneurial Operating System for running a business | [Gino Wickman](https://x.com/ginowickman)'s [*"Traction"*](https://www.amazon.com/Traction-Get-Grip-Your-Business/dp/1936661837) |

## Code

Readable, changeable code, and agents that write it well.

| Skill | What it does | Based on |
|---|---|---|
| [clean-code](https://thegoodguys.la/skills/clean-code) | Readable, maintainable code through naming, small functions, and clean error handling | [Robert C. Martin](https://x.com/unclebobmartin)'s [*"Clean Code"*](https://www.amazon.com/Clean-Code-Handbook-Software-Craftsmanship/dp/0132350882) |
| [harness-audit](https://thegoodguys.la/skills/harness-audit) | Audit and harden a repo's AI coding agent harness across the 6 Factory Stations and Autonomy Ladder (L0–L5) | [AI Developer Toolkit](https://developertoolkit.ai/en/ladder/) & [`@wondelai/harness-audit`](https://github.com/wondelai/harness-audit) |
| [pragmatic-programmer](https://thegoodguys.la/skills/pragmatic-programmer) | Meta-principles: DRY, orthogonality, tracer bullets, design by contract | [Andrew Hunt](https://x.com/pragmaticandy) & David Thomas's [*"The Pragmatic Programmer"*](https://www.amazon.com/Pragmatic-Programmer-journey-mastery-Anniversary/dp/0135957052) |
| [refactoring-patterns](https://thegoodguys.la/skills/refactoring-patterns) | Named refactoring transformations to improve code structure safely | [Martin Fowler](https://x.com/martinfowler)'s [*"Refactoring"*](https://www.amazon.com/Refactoring-Improving-Existing-Addison-Wesley-Signature/dp/0134757599) |
| [software-design-philosophy](https://thegoodguys.la/skills/software-design-philosophy) | Managing complexity through deep modules and information hiding | [John Ousterhout](https://x.com/JohnOusterhout)'s [*"A Philosophy of Software Design"*](https://www.amazon.com/Philosophy-Software-Design-2nd/dp/173210221X) |
| [technical-documentation](https://thegoodguys.la/skills/technical-documentation) | Audit, write, and improve developer docs: reader fit, procedures, code samples, API reference, changelogs | [Google](https://developers.google.com/style)'s *Developer Documentation Style Guide* |
| [working-with-legacy-code](https://thegoodguys.la/skills/working-with-legacy-code) | Safely change untested code: seams, characterization tests, sprout/wrap, dependency breaking | [Michael Feathers](https://x.com/mfeathers)' [*"Working Effectively with Legacy Code"*](https://www.amazon.com/Working-Effectively-Legacy-Michael-Feathers/dp/0131177052) |

## Architecture

Systems that scale, survive production and stay fast.

| Skill | What it does | Based on |
|---|---|---|
| [clean-architecture](https://thegoodguys.la/skills/clean-architecture) | The Dependency Rule: dependencies point inward from frameworks to entities | [Robert C. Martin](https://x.com/unclebobmartin)'s [*"Clean Architecture"*](https://www.amazon.com/Clean-Architecture-Craftsmans-Software-Structure/dp/0134494164) |
| [ddia-systems](https://thegoodguys.la/skills/ddia-systems) | Data system design: storage engines, replication, partitioning, consistency | [Martin Kleppmann](https://x.com/martinkl)'s [*"Designing Data-Intensive Applications"*](https://www.amazon.com/Designing-Data-Intensive-Applications-Reliable-Maintainable/dp/1449373321) |
| [domain-driven-design](https://thegoodguys.la/skills/domain-driven-design) | Model software around business domains with bounded contexts and aggregates | [Eric Evans](https://x.com/ericevans0)'s [*"Domain-Driven Design"*](https://www.amazon.com/Domain-Driven-Design-Tackling-Complexity-Software/dp/0321125215) |
| [high-perf-browser](https://thegoodguys.la/skills/high-perf-browser) | Web performance: network protocols, resource loading, browser rendering | [Ilya Grigorik](https://x.com/igrigorik)'s [*"High Performance Browser Networking"*](https://www.amazon.com/High-Performance-Browser-Networking-performance/dp/1449344763) |
| [release-it](https://thegoodguys.la/skills/release-it) | Production-ready systems: circuit breakers, bulkheads, timeouts, retry logic | [Michael Nygard](https://x.com/mtnygard)'s [*"Release It!"*](https://www.amazon.com/Release-Design-Deploy-Production-Ready-Software/dp/1680502395) |
| [system-design](https://thegoodguys.la/skills/system-design) | Scalable distributed systems: load balancing, caching, database scaling | [Alex Xu](https://x.com/aleaborysov)'s [*"System Design Interview"*](https://www.amazon.com/System-Design-Interview-insiders-Second/dp/B08CMF2CQF) |

## Work with us

The Good Guys builds AI systems that run whole parts of a business: content, SEO and AI search,
outbound, conversations, meeting booking and lead routing. If you want these running for you
instead of by you, book a call at https://thegoodguys.la.

## License and credits

MIT. See [LICENSE](LICENSE). The book-framework skills and the original journeys are adapted from
the MIT-licensed [Wondel.ai skills library](https://github.com/wondelai/skills); several AI search
skills adapt [OnVoyage AI's GTM engineer skills](https://github.com/onvoyage-ai/gtm-engineer-skills)
(MIT). Book and framework names belong to their authors and publishers; these skills summarize
published ideas and are not endorsed by them.
