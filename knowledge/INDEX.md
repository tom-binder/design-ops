# design-ops knowledge base – index

> **Rule:** Never load everything. This index states which file is read in which phase or by which skill.
> Knowledge is tool-neutral: rubrics apply to Figma frames just as to code components.

## Structure

| Folder | Content | Character |
|---|---|---|
| `identifiers.md` | Identifiers and language rules | **binding** – canonical machine identifiers, language per text type |
| `rubrics/` | Check catalogues with concrete check questions and severity | **checkable** – basis for critique |
| `house/` | The designer's **core** principles and anti-patterns (always apply) | **normative, personal** – differentiator |
| `methods/` | Procedures (define style without references, choose design system, choose key screens) | loaded by skills |
| `profiles/` | Design profiles (`business-app`, `expressive`, …) with their own principles/anti-patterns | load only what `STATUS.md` → `profile` selects (`house/README.md`) |
| `standards/` | Norms and guidelines in own words with reference | reference, identifiers exact |
| `platforms/` | Platform guidelines as link + "what is different" | load per project |

## When to load what

| Phase / skill | Read |
|---|---|
| Every skill, when writing identifiers or project documents | **`identifiers.md`** (language rules, canonical identifiers) |
| Research (`dops-research`) | project `docs/research/`, `docs/01-brief.md`; tool `bin/refs-check.py` (thumbnails) – no rubrics |
| 1–2 Discovery (`dops-grill`) | `house/principles.md` + profile, **`methods/design-system-choice.md`** (block 5c) |
| 3a Flow skeleton (`dops-slices` mode 3a) | **`methods/key-screens.md`** (selection, coverage list), `house/principles.md` + profile |
| 3 Flows & slices (`dops-slices`) | `house/principles.md` + profile, **`rubrics/state-coverage.md`**, `rubrics/b2b-patterns.md` (only profile `business-app`; sections structure, permissions, status), `rubrics/flows.md` (F2, F3, F7, F10 as self-check) |
| 3b Structure low-fi (`dops-wireframe`) | `rubrics/state-coverage.md`, `rubrics/component-architecture.md` (build stages – stage 1, target structure, rules 1–9), `rubrics/flows.md` (F2, F3, F7); tools `bin/figma-wireframe-kit.js`, `bin/state-matrix.py` + `bin/figma-state-coverage.js`, `bin/figma-structure-audit.js` |
| 3b Low-fi rounds (`dops-critique` scope `lofi`) | `rubrics/flows.md`, `rubrics/state-coverage.md`, `rubrics/heuristics.md`, `rubrics/consistency.md` (K1–K5), `house/principles.md` (user guidance) – **no** V, colour, type or profile visual rules |
| 4 Visual foundation (`dops-moodboard`) | project moodboard `docs/moodboard/`, `methods/style-definition.md` (mode B, without own references), `bin/figma-moodboard.js`, `house/principles.md` + profile, `rubrics/a11y-wcag22-aa.md` (perceivability) |
| 4a Key screens (`dops-keyscreens`) | **`methods/key-screens.md`**, project `docs/DESIGN.md` (draft) + `docs/moodboard/refs.md`, `house/principles.md` + profile, `rubrics/component-architecture.md` (build stage 1), `rubrics/visual-quality.md` (V1–V6 as self-check), `rubrics/a11y-wcag22-aa.md` (contrast) |
| 5 Content | `rubrics/heuristics.md` (H2, H9), `house/principles.md` + profile |
| 5b Component API | **`rubrics/component-architecture.md` (component API, component pages)**, `rubrics/state-coverage.md` (Z12), `rubrics/a11y-wcag22-aa.md` |
| 6 Screens | `house/principles.md` + profile, **`rubrics/component-architecture.md` (build stages, target structure, KA11–KA14)**, `rubrics/state-coverage.md`, `rubrics/visual-quality.md` (V1–V6 as self-check), per project `platforms/*` |
| **7 Refinement – critique (`dops-critique`)** | **all `rubrics/*`** (b2b-patterns only with profile `business-app`; incl. component architecture, **flows**, **visual quality**), `house/principles.md` + profile, `house/anti-patterns.md` + profile anti-patterns; measurement scripts `bin/figma-visual-audit.js`, **`bin/figma-structure-audit.js`** |
| 8 Presentation | **`rubrics/presentation.md`**, `rubrics/component-architecture.md` (rules 7–8), `house/principles.md` + profile; check script **`bin/figma-check-prototype.js`** |
| 7 Refinement – implementation (`dops-review`) | affected rubric sections according to finding; the project's `reviews/regressions.md` |
| Retro (`dops-retro`) | `feedback/*`, all review logs of the project; `bin/retro-data.py` (comments, rounds, stories – fixed metrics); `bin/dops-time.py` (costs), `bin/rule-audit.py --projekt` (rule usage) |

## Severity (for all rubrics)

| Severity | Meaning | Consequence in refinement |
|---|---|---|
| 0 | no problem / taste | do not report |
| 1 | cosmetic | only if time permits |
| 2 | minor – disturbs, task succeeds | fix if cheap |
| 3 | major – error, detour, misunderstanding likely | **fix before design freeze** |
| 4 | critical – task fails, barrier, permission/data leak | **blocker** |

Exit criterion of a refinement round: no open findings with severity ≥ 3.

## Maintenance
- **Rule budget** (FB-006.4, `house/README.md`): regular only with evidence from ≥ 2 projects or a norm, otherwise `[Candidate]`; `bin/rule-audit.py` measures inventory, duplicates, candidate share, load weight (warning > 8,000 words per load set) and citations.
- New insight from a project → into the project's **profile**; if it applies regardless of profile → `house/` (core); if generally valid beyond the designer's style → rubric.
- Every rubric change → `CHANGELOG.md`.
- Effectiveness check: compare critique with and without the rubric; keep only what measurably improves findings.
- Copyright: never copy norm texts (ISO), only own wording + reference. WCAG may be quoted with source (W3C).
