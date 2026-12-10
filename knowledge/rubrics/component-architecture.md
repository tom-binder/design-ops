# Rubric: Component architecture (Atomic Design)

> Target structure and check questions for design files whose screens consist entirely of nested components – so that presentation, prototype and later code components are fed from **one** source.
> Terms after Brad Frost, *Atomic Design* (2016): **Atoms · Molecules · Organisms · Templates · Pages**. https://atomicdesign.bradfrost.com/
> Finding ID prefix: `KA`. Applies to Figma; the hierarchy carries over 1:1 to code (code-first).

## Component API first (phase 5b, since 0.4.0)
> Occasion: FB-001.4 – components were built out of screens and had to be parameterised afterwards.

**Principle:** A screen is a *configuration* of components. Everything that differs between usages is a **property** – never an override.

Before the first screen, the **API** of every component is defined in `docs/DESIGN.md` → "Component API" and approved by the designer:

| Field | Content |
|---|---|
| Level · name | `Molecules/Line item` |
| Purpose | one sentence |
| Variant properties | axes and values (`Type=Catalog\|Free`, `Density=…`, `State=Default\|Hover\|Focus\|Disabled\|Error`) |
| Boolean properties | parts that can be shown/hidden (`Attachment`, `Tag`, `Action`) |
| Text properties | every replaceable text |
| Instance swap | replaceable icons/subcomponents (`Icon`, `Avatar`) |
| Slots | free content areas (`Content`, `Actions`) |
| Bound variables | spacing, radii, colours, density – **all** dimensions |
| Layout | Auto Layout (direction, hug/fill), no absolute children except overlays; width FILL (container limits via width and padding) or HUG (follows the content), FIXED only with justification |
| States | from `rubrics/state-coverage.md` Z12 |
| A11y | name, role, focus, target size |

**Build order (stage 2, full structure):** tokens → atoms → molecules → organisms → templates → *then* pages; flatter in stage 1, see "Build stages". A component counts as done when every property named in the API can be toggled in Figma (test instance per axis).

**Override rate:** share of outer instances with overrides other than content (text, properties). Target **0 %**; every hit is an API finding → add a property.

## Build stages (since 0.7.0)
> Occasion: FB-009.3 – deep nesting, slots and many variants from the start made manual editing and positioning hard while the layout was still moving.

Components and tokens apply **always**; the *depth* of the structure grows with the stability of the layout. Stage in `STATUS.md` → `build_stage`.

| | **Stage 1 – flat** (phase 3b, phase 6, refinement until the freeze) | **Stage 2 – full** (after the design freeze, before phase 8) |
|---|---|---|
| Tokens, text styles | all values bound (rule 2) | unchanged |
| Atoms, molecules | as components with API (phase 5b) | unchanged |
| Organisms | only what occurs identically in ≥ 2 screens (header, navigation), **without** slots | extract recurring areas (KA4) |
| Templates / app shell | none – screens are Auto Layout frames with instances | templates with content area (rule 5, KA5) |
| Screens | component set `Pages/SC-xx` with variants `State` (for state coverage and presentation) – content directly editable in the variant | variants use template and organism instances |
| Instance swap, slots | only for icons | for content areas and replaceable parts |
| Nesting | at most **3** instance levels (screen › molecule › atom › icon) – `figma-structure-audit.js` → `instanceDepth` (`MAX_DEPTH = 3`) | no limit, typically 5 (raise `MAX_DEPTH`) |

**Switch to stage 2:** in `dops-review` as a separate step after the freeze – extract organisms and templates, convert variants, before/after screenshot comparison (no visual change), structure audit. Then `build_stage: 2`.
**Build order** in stage 1: tokens → atoms → molecules → (shared organisms) → pages.

## Component pages
Each level is a **section with Auto Layout** (wrap, fixed gap) – new components and variants cannot overlap. No freely placed components on the page.

## Target structure

| Level | Content | Examples (procurement) | Data | Figma location | Name |
|---|---|---|---|---|---|
| **Atoms** | smallest UI building blocks, tokens only | button, input field, checkbox, status badge, avatar, icon | placeholder | page `Components` · section Atoms | `Atoms/Button` |
| **Molecules** | small groups of atoms with one task | line item, approval path stage, history entry, filter chip group, budget display | placeholder | section Molecules | `Molecules/Line item` |
| **Organisms** | self-contained areas | approval path (complete), line item list, data table, history, app header, side navigation, mobile action bar, drawer | placeholder/example | section Organisms | `Organisms/Approval path` |
| **Templates** | page layouts without real content, with content area (slot) | app shell desktop, app shell mobile, detail page, list page, drawer layout | none | section Templates | `Templates/App shell desktop` |
| **Pages** | concrete screens = template + organisms + real content; states as variants | SC-02 Catalogue, SC-07 Request detail, SC-09 Approval mobile | from `docs/05-content.md` | page `Screens` | `Pages/SC-07 Request detail` with variants `Role=…, State=…` |
| **Usage** | instances of pages | slice pages (with story labels), presentation, prototype | – | S01 …, `Presentation`, "Prototype" | – |

**Rules**
1. **Never detach.** Each level consists of instances of the level below; a deviation = new variant or property, not a detach.
2. **Variables instead of values.** Colours, spacing, radii, density only via variables; text only via text styles.
3. **Properties instead of overrides.** Text, icons, visibility, states via component properties (text, boolean, instance swap, variant).
4. **Data only at pages level.** Atoms to templates contain placeholders; real content (Lisa, A-2026-0142, € 2,874.00) only in pages.
5. **Slots for layouts.** Templates have a content area as an instance swap property (placeholder component) or native slots, if available.
6. **Variants where they belong together.** One component set per screen; states/roles as variant properties. No mega sets across different screens.
7. **Usage without overrides.** Instances in presentation/prototype are only scaled, cropped (clip frame) or switched via variant property – no text override (otherwise no updates).
8. **Annotations outside.** Story labels, callouts, numbers sit as a separate layer **above** the instance, never inside it.
9. **Prototype connections** on a separate prototype page on instances, not in main components (otherwise they apply everywhere).

## Check questions

| ID | Check | Measurable via |
|---|---|---|
| KA1 | Do all screens consist of library instances (no loose frames/texts that look like components)? | share of instances among visible nodes per screen |
| KA2 | Are there detached components? | Plugin API `detachedInfo` on frames |
| KA3 | Are all colours/spacing/radii bound to variables; texts to text styles? | `boundVariables`, `textStyleId` |
| KA4 | (Stage 2) Are there recurring areas that are not (yet) an organism component? | same structure ≥ 2× in different screens |
| KA5 | (Stage 2) Do templates (app shells) exist and do all screens use them? | pages contain a template instance |
| KA6 | Are screens component sets with meaningful variant properties? | page `Screens`, property names |
| KA7 | Is real project data logic contained in atoms–templates (violation of rule 4)? | texts in main components |
| KA8 | Do components have descriptions (purpose, variants, a11y note) and consistent names per level? | `description`, naming scheme |
| KA9 | Are instances in presentation/prototype override-free? | override list of the instances |
| KA10 | Does every organism/molecule component correspond to a pattern from `docs/03-flows.md` → Patterns or `DESIGN.md` → Components? | name ↔ documentation comparison |
| KA11 | **Auto Layout everywhere, widths responsive?** No frames without Auto Layout with several children, no absolute children except overlays. Widths follow the container (FILL, limited by its width and padding) or the content (HUG); FIXED only for elements ≤ 48 px (icons, avatars, icon buttons) or with justification (e.g. sidebar, dialog width as token) – clarified since 0.7.0 (FB-009.5; norm: WCAG 2.2 SC 1.4.10 Reflow). | `bin/figma-structure-audit.js` → `noAutoLayout`, `absoluteChild`, **`fixedWidth`** (`fixedWidthQuote`) |
| KA12 | **Override rate 0 %?** Differences between usages run via properties, not overrides. | `figma-structure-audit.js` → `overrideQuote` (strict: excluding layout sizing and colour via variable), `overrideFelder`, `overrides`; `overrideQuoteInklVariable` as a hint |
| KA13 | **No overlap** – neither components on the pages nor siblings in frames without Auto Layout. | `figma-structure-audit.js` → `overlapTop`, `overlapInside` |
| KA14 | **API complete?** Every property from `DESIGN.md` → Component API exists and visibly switches (variant change, booleans, swaps). | API ↔ `componentPropertyDefinitions` comparison + test instance |
| KA15 | [Candidate] **External design system** (`STATUS.md` → `design_system` ≠ own): Are DS components used as library instances – local copies only as a documented extension (`DESIGN.md` → "Design system foundation")? | instances with library main component vs. local rebuilds of the same name |

## Audit metrics (for report and presentation)
Instance rate per screen · number of detached elements · number of unbound values · components per level · screens as component (x/y) · override-free presentation instances (x/y) · **override rate per page** · frames without Auto Layout · absolute children · overlaps · **fixed widths (`fixedWidthQuote`)** · **max. nesting depth (`maxInstanceDepth`, stage 1 ≤ 3)**.
