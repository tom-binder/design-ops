---
status: "Core – applies in every project"
---
# Anti-patterns – core

> Applies in every project. Profile-dependent anti-patterns: `knowledge/profiles/*-anti-patterns.md`. Finding ID prefix: `X`; IDs globally unique and stable.

| ID | Anti-pattern | Instead |
|---|---|---|
| X3 | Status only as a colour dot | icon + text + colour |
| X6 | System language in the UI ("Workflow-Step 2 pending") | status sentence: who · what · when |
| X7 | Invented data/features without marking | `[ASSUMPTION]` + documentation, or leave out |
| X8 | Duplicate entry points for the same function (two searches on one screen) | one entry point per context |
| X9 | Fixed viewport heights with empty leftover space in presentation screens | align frame height to content |
| X10 | Dead-end empty states ("No data") | next sensible step |
| X12 | Screens copied as loose frames, presentation with screenshots or overridden instances | screen components, instances without overrides (P22) |
