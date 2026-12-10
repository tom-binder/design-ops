---
profile: expressive
status: "Draft – to be reviewed by the designer"
source: "Design practice marketing/brand; Material 3 Expressive, Apple HIG (Hierarchy), NN/g (Hero, Text on images)"
---
# Profile: expressive (marketing, brand, "Dribbble look")

> **When:** landing pages, marketing and campaign pages, product pages, portfolios, onboarding, brand experiences, pitch and showcase screens – first impression, emotion, conversion.
> **Stance:** expression is intent. Gradients, glass, depth, illustration, large typography and hero sections are **allowed and welcome** – but with the same craft as everywhere: hierarchy, legibility, tokens, components.
> Applies **in addition** to `house/principles.md` (core) and `profiles/expressive-anti-patterns.md`. Finding ID prefix: `P` (P31 ff.).

## Stage & message

> **[Candidate]** = not yet evidenced in ≥ 2 projects (rule budget, FB-006.4): is checked, but findings are reported separately and at most with severity 2; `dops-retro` promotes or deletes.

**P31 – One stage, one message.** [Candidate] Every hero section has exactly one core message (headline ≤ ~8 words), one supporting sentence and one primary action above the fold. Secondary action optional, visibly subordinate.

**P32 – Expression follows hierarchy.** [Candidate] Effects (gradient, glass, shadow, depth, motion) guide the eye to what matters most – never against the reading order. One dominant effect per section.

**P33 – Deliberate display typography.** [Candidate] Large font sizes from a dedicated display scale (e.g. 40 · 56 · 72 · 96), tighter tracking for display, at most two families; body text stays ≥ 16 px with 45–75 characters per line.

**P34 – Legibility on images and gradients is measured.** [Candidate] Text on photo, gradient or glass meets 4.5:1 (large text 3:1) at the **least favourable** spot – with scrim, overlay or text plate instead of hope.

## Rhythm & imagery
**P35 – Generous, regular rhythm.** [Candidate] Sections follow a vertical grid of tokens (e.g. 64 · 96 · 128); white space is a design tool, but used evenly.

**P36 – One art direction.** [Candidate] One image style (photo, illustration or 3D), one colour world from tokens, one lighting and perspective logic – no style mix from stock sources.

**P37 – Effects are tokens.** [Candidate] Gradients, blur, shadows, glass, radii as named variables/styles (`gradient/hero`, `effect/glass`), not set freely – so that expression stays consistent and changeable.

## Motion & responsiveness
**P38 – Motion with purpose.** [Candidate] Animation guides the eye, explains a relationship or gives feedback; respects "reduce motion"; nothing important only in motion.

**P39 – Art direction per breakpoint.** [Candidate] Hero and image crop are composed specifically for mobile (focus, crop, font size), not just scaled down.

**P40 – Beautiful and fast.** [Candidate] Choose image sizes, formats and effects so the page appears fast; the first visible area carries the message even without images.
