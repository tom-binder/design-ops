# Rubric: Presentation (phase 8)

> Occasion: RETRO-001 – 29 % of the designer's comments concerned the presentation; slides were skipped while presenting (FB-001.1). Finding ID prefix: `PR`.
> Principle: The presentation tells the story of **UX thinking** (problem → roles → decisions → solution → system → outlook); the screens prove it.

## Rules

| ID | Rule | Check |
|---|---|---|
| PR1 | **The slide chain has no gaps.** Every slide leads forward and back to its neighbouring slide, the first slide is the flow start, numbers without gaps. | `bin/figma-check-prototype.js` → `ok: true` – **mandatory after every slide change**, otherwise no "done". Only reactions of the slide itself are counted (click/→/space forward, ← back); links on child nodes (step bar, cards) are allowed and informational only. |
| PR2 | **Screens large enough.** One screen per slide at full legibility; flows as a **slide series with step bar**, not as a row of mini screens. | Desktop: screen width ≥ 60 % of the **content width** (1920 px − 2 × 96 px margin = 1728 px → ≥ 1037 px). Mobile: screen height ≥ 60 % of the slide height (≥ 648 px of 1080). Justified exception in the review log. |
| PR3 | **Screen frame outside.** Frame and shadow lie outside the screen frame, are not clipped, uniform radius. Screens cropped to an aspect ratio (e.g. 16:10). | structure audit + visual check |
| PR4 | **Live instances without overrides** (P22). Number markers and callouts as a separate layer above, at the intended spot. | `figma-structure-audit.js` (page `Presentation`) → `overrideQuote` (strict) 0 % |
| PR5 | **Legibility before mood.** Text on backgrounds ≥ 4.5:1; tables/text on surfaces with their own colour; presentation font ≥ 20 px body text at 1920 × 1080. | calculate contrast |
| PR6 | **Every claim has evidence.** A decision/rule slide is followed by the screen or detail that shows it. | slide list: claim → evidence |
| PR7 | **Terms as in the app** (glossary `CONTEXT.md`), no new synonyms on slides. | comparison |
| PR8 | **Nothing "cobbled together" for the presentation.** States shown exist as pages variants; if one is missing, build it in the product first. | instance source = page `Screens` |
| PR9 | **Process at the end**, short; outlook as "Next steps". | storyline |
| PR10 | **Measure spacing and alignment** as in the product (Auto Layout, grid of the slide template). | structure audit → `gridOff` (set grid in `GRID`) |

## Storyline pattern (60 min, UX audience)
Problem & briefing → core jobs → roles & personas → rules/decisions (DDR map) → core flow per role (slide series) → evidence (status, rules) → system (components, tokens) → outlook/research plan → process.
