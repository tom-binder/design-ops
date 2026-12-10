---
status: "Core – applies in every project, independent of profile"
source: "from the designer's decisions (project A DDR-001 … DDR-029, RETRO-001)"
---
# House principles – core

> Applies **always**, whether business app, marketing site or consumer app. Style- and domain-dependent principles live in the **profiles** (`knowledge/profiles/`, see `house/README.md`).
> IDs are globally unique and stay stable, even if a principle moves to a profile. Finding ID prefix: `P`.
> Principles are guardrails, not dogmas – deviation is allowed, but justified as a DDR.

## User guidance

**P3 – Show consequences before the action.** Whoever submits sees beforehand what will happen and who is involved. *(approval path preview, US-01.4)*

**P6 – No dead end.** Every rejection, every empty state, every lock offers a sensible next step. *(DDR-004 "Catalogue only" → catalogue suggestion, US-03.5)*

**P8 – Measured friction.** As many required fields as needed for the next step to succeed without a follow-up question – no more; too much friction breeds workarounds. *(DDR-004)*

## Perception & accessibility

**P17 – No icon without a name, no avatar without a name.** Exceptions only for universal actions (search, close, more). *(DDR-014, DESIGN.md)*

## Craft

**P30 – Precision is visible.** Lines run through, values sit on one axis, units sit next to the value. Small misalignments undermine trust in a business app.

## Process

**P18 – Make decisions visible.** Non-trivial decisions with rejected options as a DDR – they are evidence and a basis for learning.

**P19 – Mark assumptions, don't hide them.** Whatever is guessed is marked `[ASSUMPTION]` and communicated openly (proto-personas, thresholds).

**P20 – Depth before breadth.** One end-to-end core flow across all roles beats many half-finished screens. *(delivery focus project A)*

## Architecture

**P21 – Everything is a component.** From atom to screen, the design consists of nested components (Atomic Design); screens are component sets with states as variants. One change takes effect everywhere. *(project A, 19.10.2026)*

**P22 – Show from one source.** Presentation, prototype and detail views use instances of the screen components – scaled, cropped, switched, but never overridden. *(project A, 19.10.2026)*
