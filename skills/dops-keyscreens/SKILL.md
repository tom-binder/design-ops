---
name: dops-keyscreens
description: "design-ops phase 4a – fixes the design direction on 2–3 key screens in hi-fi with real content before the full flows and slices are cut. Key screens together cover the product's whole visual vocabulary (navigation, cards, lists, forms, data display, one state). Iterated in rounds K1–K3 via Figma comments until the designer approves the direction; then comments are reconciled into DESIGN.md, a direction DDR and PNG exports. Use for \"key screens\", \"design direction\", \"direction approval\", phase 4a, \"Leitscreens\", \"Designrichtung festlegen\", \"Richtungs-Freigabe\"."
---

# dops-keyscreens – design direction on key screens (phase 4a)

## Goal
Decide how the product looks and feels **on a few real screens** before volume is built. Layout, shell, density, type and imagery are settled here, not in refinement rounds (origin: FB-014 – project B: 12 of 15 DDRs after phase 4 were basic layout/style decisions, S01 needed 8 rounds to the freeze).
**Harvest, don't throw away:** key screens are built like hi-fi (variables, auto layout, components where repeated); phase 5b derives the component API from them, phase 6 turns them into real screens.

## Prerequisites
- `STATUS.md` → `fidelity: hifi` or `code` (mandatory); `lofi-hifi`: optional, after 3b as the first hi-fi stage.
- Phase 3a done: `docs/03-flows.md` → section `## Key screens` (selection with coverage), core flows as a list.
- Phase 4 moodboard done: confirmed references, style profile and **draft tokens** in `docs/DESIGN.md` (`version: 0.x`).

## Load
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents and Figma text (labels, notes) in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`. Screen content uses the product UI language from the PRD.
**Prerequisites:** `python3 "$DOPS_HOME/bin/dops-doctor.py" --skill dops-keyscreens` – if something is missing, ask the designer and only after consent run `--fix --only <id> --yes` (AGENTS.md → Prerequisites).
`STATUS.md` (`moodboard`, `profile`, `design_system`), latest handoff, `docs/03-flows.md` (`## Key screens`), `docs/DESIGN.md`, `docs/moodboard/refs.md`, `docs/CONTEXT.md`, `docs/02-prd.md`, `docs/01-personas.md`, `docs/research/*.md` (content, data); knowledge: `knowledge/methods/key-screens.md`, `house/principles.md` + profile, `rubrics/component-architecture.md` (build stage 1), `rubrics/visual-quality.md` (V1–V6 as self-check), `rubrics/a11y-wcag22-aa.md` (contrast). Figma skill `figma-use` before the first `use_figma`.

## Procedure
1. **Check the selection** (`03-flows.md` → `## Key screens`) against the coverage list in `methods/key-screens.md`: every vocabulary element is covered by at least one key screen, or deliberately excluded. Gaps → propose a swap (questionnaire).
2. **Tokens into Figma:** the draft values from `DESIGN.md` as variables (`Color`, `Spacing`, `Radius`, text styles) – DESIGN.md stays the source (principle 8). With an existing DS: its library, themed.
3. **Build key screens** on page `Key Screens`: one frame per key screen in the main breakpoint, plus the second breakpoint for one screen if responsive behaviour is a direction question. **Real content** from PRD, research and CONTEXT (no lorem ipsum), realistic data volumes, one meaningful state (e.g. empty, error, live). Build stage 1: auto layout, variables, components only for elements repeated within or across key screens.
4. **Variants only where open:** if the moodboard left a tension open (e.g. dense vs. airy), build max. 2 variants of the affected screen side by side, labelled – not a second complete set.
5. **Self-check before showing:** V1–V6, contrast of text and interactive elements (WCAG AA), legibility of numbers; fix before the designer sees it.
6. **Round K<n>:** the designer comments in Figma (convention `reviews/README.md`); export with `figma-comments.py list --out reviews/K<n>-comments.md`; triage as questionnaire; implement; short log `reviews/K<n>.md` (changes, open points). Independent critique only on request: `dops-critique` in its own session, standard scope limited to page `Key Screens` (no state coverage, no build-stage-2 rules). **Max. 3 rounds**; after K3 open points become DDR `[TBD]` or go to phase 7.
7. **Direction approval** (the designer says so explicitly): **reconcile once** –
   - Figma comments and decisions → `docs/DESIGN.md` (final token values, `version: 1.0.0`, style origin with M-IDs and key-screen references, component rules seen on the key screens),
   - DDR "Design direction" (`area: Visual system`, value in `docs_language`): what was decided, which alternatives were dropped, which references,
   - moodboard comments in Figma → `refs.md` columns "I like / I don't like", status confirmed/rejected,
   - PNG export of every approved key screen to `docs/key-screens/<SC-id>-<slug>.png` (Figma MCP screenshot), list with Figma node links in `docs/key-screens/README.md`,
   - harvest list for phase 5b: components that emerged, with observed variants/properties → draft in `DESIGN.md` → "Component API".

## Rules
- **Few screens, full vocabulary.** 2–3 screens; more only if one vocabulary element cannot fit otherwise.
- **Direction, not completeness.** States and edge cases beyond one example belong to the slices.
- **Vault minimum** (works without the Figma file): DESIGN.md, direction DDR, `refs.md`, PNG exports, harvest list. Figma is the workspace; the vault holds what is needed to continue elsewhere.
- Terms only from `CONTEXT.md`; new terms there. Flow insights → `03-flows.md`.

## Fidelity path `code`
Key screens as static HTML/CSS pages with the draft tokens as CSS variables; the designer comments in the browser with `pinpoint serve --dir <folder>` (optional – if missing, inform and ask; fallback: comments in chat with screenshot); rounds read `pinpoint list --out reviews/K<n>-comments.md`, replies via `pinpoint reply <n> … --status implemented`; export = screenshots in `docs/key-screens/`.

## Wrap-up
- `STATUS.md`: phase 4a completed (status value in `docs_language`), log with rounds and Figma version, next step "Phase 3 (full flows and slices) with `dops-slices`".
- `python3 "$DOPS_HOME/bin/check-md.py" --fix .` → "OK"; time `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase 4a`; commit at direction approval: "Phase 4a: design direction on key screens".
- **Figma version** (README principle 13): with the Figma MCP save-version tool (`save_file_version`: file key, title, description) – per round "K<n> · <short>", at approval "4a · Direction approved" (in `docs_language`); title into the log line.
- Then **`dops-handoff`** (handoff #2) and clear the context.
