# Rubric: Consistency & traceability (design ↔ documentation)

> Checks whether design and project documentation match. Applies to every design-ops project.
> Finding ID prefix: `K`. Result always with location **in the design** (page/frame/element) **and** in the document (file/section/ID).

| ID | Check | Source → target | Typical finding | Consequence in refinement |
|---|---|---|---|---|
| K1 | **Story → screen** | every acceptance criterion in `docs/stories/S*.md` | criterion not visible in any state | add a state **or** deliberately drop the criterion (update the story) |
| K2 | **Screen → story** | every functional element / every state in the design | element without a requirement (feature creep, invention) | add to the story **or** remove the element |
| K3 | **DDR → design** | every decision in `docs/decisions/` with status `accepted` | design contradicts the DDR or does not implement it | correct the design **or** new DDR, old one → `superseded` |
| K4 | **Glossary → UI** | `docs/CONTEXT.md` (UI label, "Do not use") | synonym, deviating spelling, forbidden term in the UI | correct the text; new term → glossary |
| K5 | **Content → UI** | `docs/05-content.md` (microcopy, status sentences, sample data) | deviating text, invented data | align the text **or** update the content document |
| K6 | **DESIGN.md → design** | tokens, component rules, do's & don'ts | hard-coded values, rule violation, new component without documentation | use the variable/component **or** extend DESIGN.md |
| K7 | **Tokens → Figma** | `docs/tokens.json` ↔ Figma variables | drift (value, name, missing mode) | DESIGN.md is the source → align Figma |
| K8 | **Assumptions** | `[ASSUMPTION]`/`[TBD]` in all documents | assumption presented as fact in the design; open `[TBD]` | have it decided, record as DDR or content |
| K9 | **Open questions** | `STATUS.md` → open questions | question silently decided in the design | have it decided, document it |
| K10 | **Personas → design** | design consequences in `docs/01-personas.md` | design consequence not implemented (e.g. mobile, density) | adapt the design or revise the persona consequence |

## Procedure
1. For K1/K2, create a matrix *acceptance criterion × state* per slice (✓ / partial / –).
2. Check K4/K5 via the text of the frames (Figma metadata/design context) against glossary and content.
3. K7 via Figma variables against `tokens.json`.
4. Never silently "correct in the document" – the direction (adapt design vs. adapt documentation) is a decision and belongs in triage.
