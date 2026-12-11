---
project: "{{PROJECT_NAME}}"
slug: "{{PROJECT_SLUG}}"
phase: 0
language: ""   # docs/chat language for this project, e.g. de-AT, en-US; empty = user setting (dops-config.py)
profile: []   # design profiles, e.g. [business-app] or [expressive] – see $DOPS_HOME/knowledge/house/README.md
fidelity: ""   # fidelity path: lofi-hifi | hifi | code – chosen in dops-grill block 5b
moodboard: "both"   # where the moodboard lives: both (design tool leads, vault minimum) | tool | vault – asked by dops-moodboard
design_system: ""   # own | <name>, e.g. "Fluent 2"; "(provisional)" until dops-slices – knowledge/methods/design-system-choice.md
build_stage: 1   # component structure: 1 flat (until design freeze) | 2 full (templates, organisms, slots) – rubrics/component-architecture.md → build stages
updated: "{{DATE}}"
---
# Status: {{PROJECT_NAME}}

## Frame
- **Assignment:** [TBD]
- **Deadline:** [TBD]
- **Time budget:** [TBD] – per phase in the table ("Plan h"); actual times from `zeit.log` via `$DOPS_HOME/bin/dops-time.py --apply`
- **Figma file:** [TBD]

## Phases

<!-- identifier: keep in English when translating – columns "Plan h" and "Actual h (clock/active)" (dops-time.py) -->

| # | Phase | Status | Plan h | Actual h (clock/active) | Artefact |
|---|---|---|---|---|---|
| 0 | Setup | done | | | `AGENTS.md`, `STATUS.md` |
| 1 | Discovery | open | | | `docs/01-brief.md`, `docs/CONTEXT.md` |
| 2 | Product definition | open | | | `docs/02-prd.md` |
| 3a | Flow skeleton & key screens – `fidelity: hifi`/`code` | open | | | `docs/03-flows.md` → Key screens |
| 3 | Flows & slices (`hifi`/`code`: after 4a) | open | | | `docs/03-flows.md`, `docs/stories/` |
| 3b | Structure (low-fi) – only `fidelity: lofi-hifi` | open | | | Figma "Wireframe Kit", "Screens", "Flows"; `reviews/L<n>.md` |
| 4 | Visual foundation | open | | | `docs/DESIGN.md`, Figma "Moodboard" |
| 4a | Key screens / design direction – `hifi`/`code` (optional `lofi-hifi`) | open | | | Figma "Key Screens", `docs/key-screens/`, `reviews/K<n>.md` |
| 5 | Content | open | | | `docs/05-content.md` |
| 5b | Component API | open | | | `docs/DESIGN.md` → Component API |
| 6 | Screens | open | | | Figma |
| 7 | Refinement | open | | | `reviews/R<n>.md` |
| 8 | Presentation | open | | | Figma "Presentation" |

## Next step
Start phase 1: skill `dops-grill` with `docs/00-briefing.md` as the starting point.

## Relevant artefacts (for the next session)
- `docs/00-briefing.md`

## Last handoff
– none –

## Open questions
– none –

## Log
- {{DATE}}: Project created from the design-ops template.
