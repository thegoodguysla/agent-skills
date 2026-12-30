# The Compound Score

The Good Guys' proprietary competitive scoring framework. One number per brand, 0-100, built from five pillars. The name comes from the agency's core belief: marketing should produce results that compound. The score measures how much compounding force a brand's market presence has today.

Never describe this framework as "patented". It is proprietary.

## Pillars and weights

| Pillar | Weight | What it measures | Inputs |
|--------|--------|------------------|--------|
| Authority | 25 | Earned trust of the web | DataForSEO domain rank, referring domains, spam score |
| Visibility | 20 | Being found | Est. monthly organic traffic, ranked keyword count, top-10 positions |
| Message | 20 | Clarity and ownership of a position | Comprehension score, uniqueness of positioning claim vs the set, differentiation proof |
| Content Engine | 20 | Compounding content production | Cadence, pillar focus, lead magnets, active channels, case study depth |
| Brand Craft | 15 | Design system strength | Mean of the three design grade scores |

## Scoring each pillar (0-100, then weight)

Authority: domain rank relative to the set (brand rank / highest rank in the set x 70, so the top brand gets the full 70), referring domains relative to set max (0-20), spam score under 10 (+10, else 0).

Visibility: organic traffic relative to set max (0-50), ranked keyword count relative to set max (0-30), any top-10 rankings (+20, else 0).

Message: comprehension design score x 4 (0-40), positioning uniqueness within the set: claim shared by 3+ brands = 0, by 2 = 15, unique = 30; named proof backing the claim (+30, partial +15, none 0).

Content Engine: cadence 0/mo = 0, under 2 = 10, 2 to under 4 = 25, 4 or more = 40; primary lead magnet exists (+20); 2+ active social channels (+20); 3+ case studies with named results (+20).

Brand Craft: mean of uniqueness, consistency, comprehension x 10.

Relative scores: when the set maximum for a component is zero (every brand has no rank, traffic or keywords), score that component 0 for every brand. Use one authority source for the whole set: if DataForSEO rank is missing for any brand, use the fallback source (Moz DA or Ahrefs DR) for every brand and name it in the methodology.

Compound Score = sum of (pillar score / 100 x weight), rounded to integer.

## Presentation rules

- Always show the pillar breakdown, never the number alone.
- Relative pillars (Authority, Visibility) are relative to THIS report's brand set. Say so in a footnote every time: "Scores are relative to the brands in this report, not a global index."
- The client's score is not softened. Honest over comfortable.
