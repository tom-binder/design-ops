---
name: dops-slices
description: "design-ops phase 3. Derives information architecture, user flows and a screen inventory from brief, CONTEXT and PRD, and splits the work into prioritised vertical design slices (one story file per slice). Use after completed discovery/PRD, for \"slices\", \"flows\", \"IA\", \"screen inventory\", \"Slices schneiden\", \"Flows definieren\", \"Screen-Inventar\"."
---

# dops-slices – flows, IA & vertical slices

Fork of the idea behind Matt Pocock's `to-issues` (tracer-bullet slices), applied to design.

## Core idea
A **slice** is an end-to-end flow that cuts across all involved roles and screens and can be presented on its own – not "all screens of role A". The first slice is the thinnest cut that proves the product's core promise.

## Procedure
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents (flows, stories, DDRs) and Figma text in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`.
1. Read `docs/01-brief.md`, `docs/CONTEXT.md`, `docs/02-prd.md`; if present `docs/research/<topic>.md` → **scope check:** every feature classified "Expected" is in the PRD or deliberately listed as a non-goal; present gaps to the designer (questionnaire).
2. Propose the **IA**: navigation structure per role, main areas. Agree on it.
3. Define **flows** (F01…): role, trigger, steps, screens, edge cases. Terms only from `CONTEXT.md`.
4. **Screen inventory**: screen ID (`SC-xx`), name, roles, flows. Role-dependent variants as states, not as separate screens.
5. Name **patterns** that occur several times (e.g. status badge, approval panel, empty state).
6. **Cut slices** (S01…): one file per slice `docs/stories/Sxx-slug.md` from `_template.md`.
   - Priority by: user value × proof of the core promise × effort.
   - Dependencies in `depends_on`.
   - Per screen list the states per the **state catalogue** `$DOPS_HOME/knowledge/rubrics/state-coverage.md` (Z1–Z14): every applicable state is planned or excluded with a reason. Table in section `## Screens & States` (columns `Screen` · `States` · `Excluded`): **short names** separated by `;`, Z-ID in brackets – the short name becomes the value of the variant property `State` in Figma (measurable with `bin/state-matrix.py` + `bin/figma-state-coverage.js`). Short names are UI-facing labels in `docs_language`; section and column names stay as above.
   - Per slice 2–6 **user stories**: *As [role (persona)] I want [goal] so that [benefit]* (in `docs_language`); acceptance criteria (Given/When/Then for rule-based criteria); **solution approach** ("We achieve this by …"); references to DDR/F/SC.
   - Story = problem from the user's perspective, solution approach = design hypothesis – keep them separate.
   - Frontmatter: `title` always in quotes; `personas` from `docs/01-personas.md`.
6a. **Decide the design system finally** (if `STATUS.md` → `design_system` is "provisional"): check the coverage of the chosen DS against screen inventory and patterns – per pattern "DS component · themed · extension · custom" (method `$DOPS_HOME/knowledge/methods/design-system-choice.md`). Result as DDR (`area: Visual system`, value in `docs_language`), `design_system` without "provisional".
7. Present the prioritisation to the designer (table), get confirmation; open points (order, cut, DS coverage) as an interactive questionnaire (questionnaire tool, recommendation first). Consider the time budget from `STATUS.md`: what fits realistically?

## Wrap-up
- `docs/03-flows.md` complete, screen inventory with slice assignment.
- `STATUS.md`: phase 3 completed (status value in `docs_language`), slices with priority in section "Next step".
- Next phase per `STATUS.md` → `fidelity`: `lofi-hifi` → **3b low-fi** (`dops-wireframe`); `hifi` → 4 visual foundation; `code` → 3b in code or 4.
- Commit (phase end): `python3 "$DOPS_HOME/bin/check-md.py" --fix .` → "OK", "Phase 3: flows and slices".
- Then run **`dops-handoff`** (handoff #1) and clear the context.
