# House knowledge: core + profiles

> The designer's (owner's) house rules – principles and anti-patterns in two layers. Trigger: the designer, 23.10.2026 – "too business-app-heavy; depending on the project I also want a Dribbble look or hero sections".

| Layer | Files | Applies |
|---|---|---|
| **Core** | `house/principles.md`, `house/anti-patterns.md` | always – user guidance, accessibility, craft, process, component architecture |
| **Profile** | `profiles/<profile>.md`, `profiles/<profile>-anti-patterns.md` (+ rubric if any) | only if the project selects the profile |

## Available profiles

| Profile | For | Stance | Additional rubric |
|---|---|---|---|
| `business-app` | internal line-of-business applications, back office, B2B SaaS workspaces | calm, precision, efficiency | `rubrics/b2b-patterns.md` |
| `expressive` | landing pages, marketing, brand, portfolio, onboarding, showcase | expression as intent – hero, gradients, glass, large type allowed | – |

Create further profiles as needed (e.g. `consumer-app`, `editorial`, `data-viz`): file `profiles/<name>.md` + anti-patterns + entry here + CHANGELOG.

## Selecting a profile
- In the project: `STATUS.md` → frontmatter `profile: [business-app]` (list). Selected in **phase 1** (discovery), confirmed in **phase 4** (visual foundation).
- **Mixed products:** several profiles with area mapping in `docs/DESIGN.md` → "Profiles per area" (e.g. marketing pages `expressive`, app `business-app`).
- Critique and implementation load **core + selected profiles** – rules of other profiles do not apply and are not reported as findings.

## Project style (moodboard)
A project can define its style via a **moodboard** (links, screenshots, files, third-party DESIGN.md, Figma/Miro) – skill `dops-moodboard`, folder `docs/moodboard/`. Precedence: **core > project style (`docs/DESIGN.md`) > profile defaults**. Deviations from the profile are justified as a DDR; core rules (legibility, accessibility, precision, architecture) are non-negotiable.

## IDs
`P` and `X` IDs are globally unique and do not change when a principle moves between layers (references in old reports stay valid). New principles get the next free number.

## Rule budget (since 0.6.0, FB-006.4)
- A new rule (P, X, KA, V, Z, PR, F …) is **regular** only with evidence from **≥ 2 projects** or from a norm/guideline; otherwise it is added as **`[Candidate]`** with its source.
- `dops-critique` checks candidates, but reports their findings separately and at most with severity 2 (unless a regular rule covers the same finding).
- `dops-retro` promotes candidates cited in a second project and proposes deleting rules never cited across two projects. Measurement: `bin/rule-audit.py [--projekt …]` (inventory, duplicates, candidate share, load weight, citations).
