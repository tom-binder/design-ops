---
name: dops-wireframe
description: "design-ops phase 3b – builds low-fi wireframes in Figma from flows, screen inventory and stories (greyscale, real terms, auto layout, components), iterated in low-fi rounds L1, L2 and later refined to hi-fi without rebuilding. Use for \"wireframes\", \"low-fi\", \"build structure\", phase 3b, fidelity path lofi-hifi, \"Wireframes\", \"Low-Fi\", \"Struktur bauen\"."
---

# dops-wireframe – structure in low-fi (phase 3b)

## Goal
Make structure, flows and states **visible and checkable** before style emerges. Questions about IA, hierarchy and states surface on the wireframe instead of on the finished picture (origin: FB-006.1, RETRO-001: D 31 %, C 14 %).
**Transition without rebuilding:** wireframes consist of the same component names, variable roles and screen sets as hi-fi later. Phase 4 sets the real values, phase 6 refines components – screens and instances remain.

## Prerequisites
- `STATUS.md` → `fidelity: lofi-hifi` (with `hifi` 3b is skipped; with `code` wireframes in code, see below).
- Phase 3 completed: `docs/03-flows.md` (IA, flows, screen inventory, patterns), `docs/stories/S*.md` with `## Screens & States`.
- `STATUS.md` → `design_system`: with an existing DS use its library in the neutral theme instead of the kit.

## Load
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents and Figma text (annotations, flow notes, labels) in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`. Screen content uses the product UI language from the PRD.
**Prerequisites:** `python3 "$DOPS_HOME/bin/dops-doctor.py" --skill dops-wireframe` – if something is missing, ask the designer and only after consent run `--fix --only <id> --yes` (AGENTS.md → Prerequisites).
`STATUS.md`, latest handoff, `docs/CONTEXT.md`, `docs/03-flows.md`, stories in scope, `docs/01-personas.md`; knowledge: `knowledge/rubrics/state-coverage.md`, `rubrics/component-architecture.md` (target structure, rules 1–9), `rubrics/flows.md` (F2, F3, F7 as self-check). Figma skill `figma-use` before the first `use_figma`.

## Procedure
1. **Create the kit** (once per file): `$DOPS_HOME/bin/figma-wireframe-kit.js` via `use_figma` – page `Wireframe Kit`, variable collections `Color`, `Spacing`, `Radius` with **role names** (grey values), text styles `Title` · `Heading` · `Body` · `Small` · `Label`, base components `Atoms/…`, `Molecules/…`, `Templates/App Shell …`, `Annotation/Note`. Idempotent: only creates what is missing.
2. **Add missing patterns:** per pattern from `03-flows.md` one molecule/organism from kit atoms – named as they should be called in hi-fi. Structure only: greyscale, one typeface, no icons except placeholders, no effects.
3. **Build screens** on page `Screens`: per screen a component set `Pages/SC-xx <name>`, variant property `State` with the **short names from the story table** (column `States`), further properties (role, width) only if needed. Content = real terms from `CONTEXT.md` and realistic sample values, **no lorem ipsum**. Behaviour that cannot be seen as `Annotation/Note` outside the instance.
4. **Show flows:** page `Flows` – per flow one row of screen instances in step order with number and note (trigger, decision, error path).
5. **Measure** (read-only):
   - State coverage: `python3 "$DOPS_HOME/bin/state-matrix.py" docs/stories` → insert the JSON into `bin/figma-state-coverage.js` → `EXPECTED`, run via `use_figma`. Target: `missing` = 0 or a reason in the story for each missing state.
   - Structure: `bin/figma-structure-audit.js` for `Wireframe Kit` and `Screens` (adjust `PAGE_NAMES`) → no hits for `noAutoLayout`, `absoluteChild`, `overlapTop`, `instanceDepth`; `fixedWidth` only with a reason.
6. **Prepare the component API:** list of the resulting components with observed variants/properties → draft for `docs/DESIGN.md` → "Component API" (phase 5b confirms after phase 4).
7. **Low-fi rounds:** the designer comments in Figma (convention `reviews/README.md`). Critique with `dops-critique` scope **`lofi`** (separate session) → implementation with `dops-review` → `reviews/L<n>.md`. Stop: no open findings with severity ≥ 3 in F, Z, H, K; at most two rounds, then phase 4.

## Rules
- **No style in low-fi.** No brand colour, no effects, no imagery – otherwise people talk about looks instead of structure.
- **Structure like hi-fi, build stage 1** (`rubrics/component-architecture.md` → build stages): auto layout everywhere, variables instead of values, properties instead of overrides, screens as component sets – but **flat**: no templates with slots, organisms only when repeated in ≥ 2 screens, at most 3 instance levels. That keeps manual editing easy. Low-fi is not a throwaway artefact.
- **Responsive widths:** FILL (container limited via width and padding) or HUG (by content); FIXED only ≤ 48 px or justified (KA11).
- **Terms only from `CONTEXT.md`**; add new terms there.
- Feed insights back into the docs immediately: flow change → `03-flows.md`, new/dropped states → story table, fundamental decision → DDR.

## Fidelity path `code`
Wireframes as static HTML/CSS pages (one page per screen, states via query parameter), the same role names as CSS variables; comments in the browser with `pinpoint serve --dir <folder>` (optional; rounds as in `dops-review`). Figma check scripts do not apply here; state coverage by manually comparing story table ↔ state list per page (gap documented, tools: roadmap).

## Wrap-up
- `STATUS.md`: phase 3b completed (status value in `docs_language`), log with measurement results, next step phase 4 (`dops-moodboard`).
- `python3 "$DOPS_HOME/bin/check-md.py" --fix .` → "OK"; time: `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase 3b`; commit only at phase end (after the last L round): `Phase 3b: wireframes <scope>`.
- **Figma version** (README principle 13): the Figma MCP save-version tool (`save_file_version`: file key, title, description) – per build session "3b · Wireframes <scope>" (in `docs_language`); title into the log line.
- At phase end `dops-handoff`.
