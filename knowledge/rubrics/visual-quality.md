# Rubric: Visual quality (alignment, spacing, typography, legibility)

> Checks the craftsmanship of the screens – what an experienced UI team sees in seconds. Complements `a11y-wcag22-aa.md` (contrast, target sizes) and `consistency.md` (K6 tokens).
> Finding ID prefix: `V`. **Measure instead of estimating:** first run the read-only audit script `bin/figma-visual-audit.js` (metrics), then look at screenshots at original size and as crops (zoom on header, table header, footers, drawer footer).
> Sources: Gestalt laws (Wertheimer; proximity, similarity, closure), Material Design 3 (Layout, Typography), Butterick *Practical Typography* (line length), WCAG 2.2 (1.4.4, 1.4.8 as orientation).

| ID | Criterion | Measurable via |
|---|---|---|
| V1 | Alignment to axes and grid | edge deviation of elements of equal rank (script: `misaligned`) |
| V2 | Spacing from the token scale, rhythm | values outside the scale, unbound spacing (script: `offScale`, `unbound`) |
| V3 | Proximity and grouping | spacing within a group < between groups |
| V4 | Visual hierarchy | one focal point per area, size/weight levels |
| V5 | Typography and legibility | text styles, minimum size, line length, line height (script: `noStyle`, `small`, `longLines`) |
| V6 | Truncation, wrapping, overflow | clipped texts, "…" on key information (script: `clipped`, `truncated`) |
| V7 | Density and white space | empty areas without function, cramped areas, frame height matching the content |
| V8 | Colour with meaning | colour only for status/action/brand/selection; unbound colours (script: `hardColors`) |
| V9 | Icons | one style, one size per context, equal optical weight, icon + text |
| V10 | States complete and consistent | hover/focus/active/disabled/error/empty/loading built the same way |

## V1 – Alignment
- Do elements of equal rank (labels, values, column headers and cells, icons in lists) sit on **one** axis? Tolerance 0 px – an offset of 1–3 px is the typical error.
- Do column header and cell content match in alignment (numbers right-aligned in header **and** cell)?
- Do lines (rails, dividers, thread lines) run through without gaps or offset?
- Are icons optically centred on the first line of text, not on the whole block?

## V2 – Spacing
- Do all spacings/paddings come from the scale in `DESIGN.md` (e.g. 4 · 8 · 12 · 16 · 24 · 32 · 48) and are they bound to variables?
- Is the same spacing repeated for the same relationship everywhere (card → card header, section → section)?
- Same inner spacing in the same components on different screens?

## V3 – Proximity and grouping
- Is the spacing within a group visibly smaller than between groups (rule of thumb: factor ≥ 1.5)?
- Does a label clearly belong to its value (closer to the value than to the next label)?
- Are related actions together, separate (destructive) ones set apart?

## V4 – Hierarchy
- Is there exactly **one** entry point per area (title, key figure or primary action)?
- Do levels differ clearly (size **or** weight **or** colour – not all three at once)?
- Does secondary information (metadata, history) not compete with the main task?

## V5 – Typography and legibility
- Every text has a text style; no free sizes/weights.
- Minimum size: 12 px only for metadata/badges; body text ≥ 14 px (desktop), ≥ 16 px (mobile).
- Line length of body text approx. 45–90 characters; wrap longer lines or limit the column.
- Numbers with tabular figures, amounts right-aligned; date and number format as per project.
- At most two font weights per area.

## V6 – Truncation and overflow
- Is key information (name, amount, status, location) **never** clipped? Truncate only free text, with access to the full text (tooltip, "Show more").
- Are containers tall/wide enough for their content (no clipped chips, buttons, fields)?
- Do components work with longer content (longest name, longest amount, translation +30 %)?

## V7 – Density and white space
- Does white space have a function (grouping, calm) – or is it leftover (empty half of a screen, frame too tall)?
- Does the density fit the task (data entry comfortable, work lists compact)?
- Does the screen fit into the reference viewport without important things slipping below the fold?

## V8 – Colour
> Profile-dependent: in the `business-app` profile, colour only carries meaning (status, action, brand, selection). In the `expressive` profile, colour may also create mood and stage (gradients, surfaces) – then it must be named as a token and its contrast measured (P34, P37).
- Is every colour surface bound to a variable and does it have a meaning?
- Is status colour not used as decoration and brand colour not used as status?
- Does the information remain understandable without colour (icon + text)?

## V9 – Icons
- One icon set, one stroke style, sizes equal per context (e.g. 16 compact, 20 comfortable).
- Same meaning = same icon everywhere; no icon for two meanings.
- Icon colour = text colour of the context (except status).

## V10 – States
- Do interactive elements have visible states (hover, focus, active, disabled) in the same pattern?
- Are empty, loading, error and success states designed and built the same way?
- Do selection (selected) and hover differ clearly?

## Audit metrics (for report)
From `bin/figma-visual-audit.js` per screen: `offScale` · `unbound` · `misaligned` · `noStyle` · `small` · `longLines` · `clipped` · `truncated` · `hardColors`. In the report as a table per slice; findings only for patterns, not for every single occurrence (one cause = one finding).
