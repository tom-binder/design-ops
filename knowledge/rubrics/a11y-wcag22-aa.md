# Rubric: Accessibility – WCAG 2.2 Level AA (design-relevant)

> Only success criteria (SC) that are decided or annotated in the **design**. Purely technical criteria are deliberately omitted.
> Source: W3C, Web Content Accessibility Guidelines (WCAG) 2.2, Recommendation 05.10.2023 (updated 12.12.2024). https://www.w3.org/TR/WCAG22/
> Finding ID prefix: `A`. Check mode: **S** = checkable in the static design · **N** = prove as annotation/specification.
> Regulatory context AT/EU: EN 301 549 references WCAG; public bodies → Web Accessibility Act (Web-Zugänglichkeits-Gesetz, WZG); certain consumer products/services → Accessibility Act (Barrierefreiheitsgesetz, BaFG, since 28.06.2025). Internal B2B software is usually not directly covered – AA is still the quality benchmark.

## Perceivable

| SC | Level | Criterion | Check question | Mode |
|---|---|---|---|---|
| 1.1.1 | A | Non-text Content | Do icons without visible text have a text alternative? Avatars never without names? | S/N |
| 1.3.1 | A | Info and Relationships | Are headings, tables, groups and required fields recognisable structurally (not only visually)? | N |
| 1.3.3 | A | Sensory Characteristics | Do instructions refer only to shape, colour, position ("the green button on the right")? | S |
| 1.3.4 | AA | Orientation | Does the mobile screen work in portrait **and** landscape? | N |
| 1.3.5 | AA | Identify Input Purpose | Are personal fields (name, email, phone) marked up for autofill? | N |
| 1.4.1 | A | Use of Color | Is information (status, error, selection, required) **never only** conveyed by colour? | S |
| 1.4.3 | AA | Contrast (Minimum) | Text ≥ 4.5:1; large text (≥ 24 px or ≥ 18.66 px bold) ≥ 3:1? Also placeholders, disabled hints, text on badges? | S |
| 1.4.4 | AA | Resize Text | Does the layout hold 200 % zoom without loss of function (wrapping instead of truncation)? | N |
| 1.4.10 | AA | Reflow | Is the content usable at 320 CSS px width without horizontal scrolling (exception: data tables)? | S/N |
| 1.4.11 | AA | Non-text Contrast | Do control boundaries, focus ring, checkbox borders, status icons, chart parts have ≥ 3:1 against their surroundings? | S |
| 1.4.12 | AA | Text Spacing | Does nothing break with increased line/letter spacing (fixed heights, truncated labels)? | N |
| 1.4.13 | AA | Content on Hover or Focus | Are tooltips/popovers dismissible, hoverable and persistent? | N |

## Operable

| SC | Level | Criterion | Check question | Mode |
|---|---|---|---|---|
| 2.1.1 | A | Keyboard | Is every function reachable by keyboard (incl. drawer, multi-select, density toggle)? | N |
| 2.4.3 | A | Focus Order | Does the focus order follow the visual and logical order; does it jump into a drawer when it opens and back when it closes? | N |
| 2.4.4 | A | Link Purpose (In Context) | Are links/buttons understandable without their surroundings ("Details" vs. "Open request A-2026-0142")? | S |
| 2.4.6 | AA | Headings and Labels | Do headings and labels describe content or purpose? | S |
| 2.4.7 | AA | Focus Visible | Does every interactive element have a designed focus state? | S |
| 2.4.11 | AA | Focus Not Obscured (Minimum) *(new in 2.2)* | Can a focused element be hidden by a sticky header, action bar or bulk action bar? | S |
| 2.5.3 | A | Label in Name | Does the accessible name contain the visible text? | N |
| 2.5.7 | AA | Dragging Movements *(new in 2.2)* | Is there a click/tap alternative for every drag interaction? | S/N |
| 2.5.8 | AA | Target Size (Minimum) *(new in 2.2)* | Are targets ≥ 24 × 24 CSS px or sufficiently spaced? (Project standard on mobile ≥ 44 px is stricter) | S |

## Understandable

| SC | Level | Criterion | Check question | Mode |
|---|---|---|---|---|
| 3.2.3 | AA | Consistent Navigation | Is navigation in the same order on all screens? | S |
| 3.2.4 | AA | Consistent Identification | Do identical functions have the same label and the same icon everywhere? | S |
| 3.2.6 | A | Consistent Help *(new in 2.2)* | Is help/contact (if present) in the same place everywhere? | S |
| 3.3.1 | A | Error Identification | Is an error named in text and associated with the field? | S |
| 3.3.2 | A | Labels or Instructions | Do all fields have visible labels (not only placeholders); are required fields and formats stated? | S |
| 3.3.3 | AA | Error Suggestion | Does the error message suggest a solution? | S |
| 3.3.4 | AA | Error Prevention (Legal, Financial, Data) | Can financially binding submissions be reviewed, corrected or confirmed (submit request, place order, approval)? | S |
| 3.3.7 | A | Redundant Entry *(new in 2.2)* | Does the person have to re-enter information already given in the same process (e.g. search term, cost centre)? | S |
| 3.3.8 | AA | Accessible Authentication (Minimum) *(new in 2.2)* | Does sign-in require a cognitive test without an alternative? (usually SSO → met) | N |

## Robust

| SC | Level | Criterion | Check question | Mode |
|---|---|---|---|---|
| 4.1.2 | A | Name, Role, Value | Are the states of custom components (toggle, tabs, expandable, selected) specified? | N |
| 4.1.3 | AA | Status Messages | Are confirmations/toasts/result counts announced without a focus change? | N |

> 4.1.1 Parsing was removed in WCAG 2.2.

## Common findings in business apps
- Status only via colour dot (1.4.1) · placeholder as label (3.3.2) · grey help texts < 4.5:1 (1.4.3) · table icon actions without text (1.1.1) · sticky action bar obscures focus (2.4.11) · checkbox borders < 3:1 (1.4.11) · drag-and-drop assignment without alternative (2.5.7).
