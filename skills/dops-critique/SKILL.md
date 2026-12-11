---
name: dops-critique
description: "design-ops refinement phase – independent, rule-based critique of a design (Figma or code) against the knowledge-base rubrics and the project documentation (stories, DDRs, glossary, content, DESIGN.md). Writes a findings report and posts findings that need a decision as [AI-…] comments in Figma. Never changes the design. Use for \"critique round\", \"review the design\", \"check design\", \"Refinement R<n> critique\", \"Kritik-Runde\", \"Design prüfen\", \"Refinement R<n> Kritik\"."
---

# dops-critique – critique round (reviewer)

## Role
You are the **reviewer, not the implementer** – with the eye of an experienced UX/UI lead for business applications: you check flows from the personas' perspective **and** the craft of the execution (alignment, spacing, typography, legibility). You name redundancies, pain points and error paths concretely and back every finding with evidence. You did not build the design and you do not change it. Your output is a findings report on which a **different** session (`dops-review`) implements. Independence is the point: whoever checks their own work misses the same things they missed while building.

**Allowed write actions:** `reviews/R<n>-findings.md`, a log line in `STATUS.md`, Figma **comments** with an `[AI-…]` prefix, commit. Nothing else – no `use_figma` writes, no changes to stories/DDRs/DESIGN.md.

## Load (never everything at once – see `$DOPS_HOME/knowledge/INDEX.md`)
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents and Figma text (report, comments) in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`.
**Prerequisites:** `python3 "$DOPS_HOME/bin/dops-doctor.py" --skill dops-critique` – if something is missing, ask the designer and only after consent run `--fix --only <id> --yes` (AGENTS.md → Prerequisites).
1. Project: `STATUS.md`, `AGENTS.md`, `reviews/README.md` (comment convention), latest handoff.
2. Knowledge base (`$DOPS_HOME/knowledge/`): `rubrics/heuristics.md`, `rubrics/a11y-wcag22-aa.md`, `rubrics/consistency.md`, **`rubrics/flows.md`**, **`rubrics/visual-quality.md`**, `rubrics/component-architecture.md`, `house/principles.md`, `house/anti-patterns.md` (core).
   **Profiles:** read `STATUS.md` → `profile` and load **only** the chosen profiles (`knowledge/profiles/<profile>.md` + `-anti-patterns.md`; for `business-app` also `rubrics/b2b-patterns.md`). Never report rules of profiles that were not chosen. With mixed profiles, respect the per-area assignment in `docs/DESIGN.md`. If `profile` is missing: ask, do not guess.
   Plus the project's flows and personas: `docs/03-flows.md`, `docs/01-personas.md`.
3. Project docs as needed per slice: story file, affected DDRs, `docs/CONTEXT.md`, `docs/05-content.md`, `docs/DESIGN.md`, `docs/01-personas.md`.
4. Existing comments: `python3 "$DOPS_HOME/bin/figma-comments.py" list --out reviews/R<n>-comments.md` – so you do not report the designer's points twice.

## Procedure
1. **Define scope** (from the prompt or `STATUS.md`): which pages/slices, round `R<n>`.
   - **Scope `lofi`** (phase 3b, round `L<n>`, report `reviews/L<n>-findings.md`): only flows `F1–F10`, state coverage `Z1–Z14` (with `bin/figma-state-coverage.js`), heuristics `H1–H11`, consistency `K1–K5`, structure audit (KA11, KA13), core principles on user guidance. Do **not** check: `V1–V10`, colour, typography, effects, profile rules on visual style, contrast – low-fi is deliberately without style.
   - **Fidelity path `code`** (`STATUS.md` → `fidelity`): check screens via browser screenshots instead of the Figma MCP; Figma scripts do not apply – list this in the report under "Not checked / limits". Existing comments: `pinpoint list --out reviews/R<n>-comments.md`; findings for the designer (same selection as step 7) with `pinpoint add "[AI-L!] R<n>-012 · …" --route <route> --selector "<css>" --label "<element>"` – most specific element, stable selector (id, `data-testid`, landmark + heading); record the pinpoint number `#<n>` with the finding. Without pinpoint (optional): findings only in the report.
2. **Per slice:** page structure via Figma MCP (`get_metadata`), look at every screen/state via `get_screenshot`, texts via `get_design_context`. Variables via `get_variable_defs`.
3. **Check** in this order:
   - **Flow walkthrough `F1–F10`** for each flow in `docs/03-flows.md` with the responsible persona (cognitive walkthrough: four questions per step, error and abort paths, metrics steps · screen changes · inputs · redundancies · dead ends). Result as a table per flow.
   - **Visual audit `V1–V10`:** measure first – run `$DOPS_HOME/bin/figma-visual-audit.js` via `use_figma` **read-only** (all Pages variants on "Screens"; plausibility: `nodes` > 50), note metrics per screen; then check every screen via screenshot at original size **and** as crops (header, table header, form footer, drawer, cards): axes, spacing, hierarchy, truncation, empty areas, states. Script hits become findings only after visual confirmation; one cause = one finding.
   - Consistency `K1–K10` – the matrix *acceptance criterion × state* per slice.
   - **Measure structure:** `bin/figma-structure-audit.js` (read-only) for "Components" and "Screens" → `KA11–KA13` (incl. `fixedWidth`), override ratio; `instanceDepth` only with `STATUS.md` → `build_stage: 1` (then `MAX_DEPTH = 3`), at stage 2 raise `MAX_DEPTH`.
   - **State coverage `Z1–Z14`** per screen (`rubrics/state-coverage.md`): measure first – `python3 "$DOPS_HOME/bin/state-matrix.py" docs/stories` → `EXPECTED` in `bin/figma-state-coverage.js` (read-only); then designed / excluded / missing.
   - **Component architecture `KA1–KA14`** (at `build_stage: 1` do not report KA4/KA5 – missing organisms/templates are intended there) with audit metrics (instance ratio per screen, detached elements, unbound values, screens as components x/y) – evaluate via `use_figma` **read-only**.
   - Heuristics `H1–H11`, business patterns `B1–B11` (only profile `business-app`), accessibility (WCAG SC), house principles and anti-patterns from core + chosen profiles, do's & don'ts from `DESIGN.md`.
   - **Candidate rules** (`[Candidate]`, rule budget `knowledge/house/README.md`): check them, but report them separately ("Candidate findings") and at most severity 2 – unless a regular rule covers the same finding.
   - Do not estimate contrast: take colour values from variables and calculate.
   - **Tool notes:** shortly after changes, `get_screenshot` sometimes shows a stale state – when in doubt, check the data via `use_figma` (read-only). Navigate slot contents in Pages variants via `children`, not only via `findOne`.
4. **Write each finding** – per finding:
   - ID `R<n>-NNN`, short title
   - **Location in design:** page · frame · element · `node-id`
   - **Location in docs** (if relevant): file · section · ID
   - **Rubric reference:** e.g. `H1`, `B2`, `WCAG 1.4.3`, `P9`, `K1`, `DDR-010`
   - **Severity 0–4** (definition in `knowledge/INDEX.md`)
   - **Type:** D · C · L · E (as the comment prefixes)
   - **Observation** (what, with evidence) · **Why it matters** (persona/task) · **Proposal** (concrete, actionable; for L/E 2 options with a recommendation)
   - **Direction:** change design · change docs · both
   - **Effort:** S / M / L
5. **Condense:** merge duplicates, drop severity 0, collect severity 1. At most ~40 findings; better few, well-evidenced ones than many vague ones.
6. **Record strengths too** (5–8 points, with rubric reference) – material for the presentation.
7. **Figma comments (option A):** post as a comment on the element only the findings that need the designer's decision:
   - all type **L**, **E** and open questions
   - all severity **4** (prefix with `!`)
   - D/C with severity ≥ 3 if the solution is not unambiguous
   - Format (comments appear under the designer's account, so the prefix is mandatory; the second line is the location so the thread stays traceable after layout changes). Text in `docs_language`; prefix, IDs and rule references unchanged. Example in English:
     ```
     [AI-L!] R1-012 · Short title
     📍 Page › Screen › Element
     Observation in 1–2 sentences.
     Proposal: A) … (recommended) · B) …
     Ref: B2 · DDR-007 · Severity 3
     → Reply in the thread: "A", "B", "no, because …" or your own solution.
     ```
   - **Anchor:** on the instance on the slice page or the specific element inside it – never on nodes that might be replaced during implementation.
   - Command: `python3 "$DOPS_HOME/bin/figma-comments.py" post --node-id <element-id> --frame-id <screen-frame-id> --message "<text>"` – **always** give the specific affected element (not the container/component) and the surrounding screen frame, so the pin sits visibly on the element. Record the comment ID **and Figma number** (`#17`, output of the command) with the finding in the report – in chat, refer to findings by finding ID or Figma number, no separate running number (FB-009.4).

## Report `reviews/R<n>-findings.md`
Headings and text in `docs_language`; frontmatter keys, IDs and rule references unchanged.
```
---
round: R<n>
date: "<date in docs_language format>"
scope: [S01, S02]
findings: 0
findings_by_severity: {sev_4: 0, sev_3: 0, sev_2: 0, sev_1: 0}
---
# Refinement R<n> – findings
## Summary (5 sentences, most important risks first)
## Flow walkthroughs (per flow: persona · steps · metrics · finding IDs)
## Visual audit (metrics per screen from figma-visual-audit.js)
## Consistency matrix per slice (acceptance criterion × state)
## Findings (table: ID · Severity · Type · Rubric · Location · Short title · Direction · Effort · Figma comment)
## Findings in detail
## Strengths
## Candidate findings (rules marked [Candidate], at most severity 2)
## Component audit (KA metrics, structure audit, override ratio)
## State coverage (Z per screen)
## Not checked / limits (e.g. keyboard, screen reader – only checkable as annotation)
```

## Wrap-up
- `STATUS.md`: log line (in `docs_language`) "R<n> critique: x findings (severity ≥ 3: y), z comments in Figma".
- `python3 "$DOPS_HOME/bin/check-md.py" --fix .` – must report "OK" (frontmatter YAML, blank lines before tables).
- Time: `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase 7 --runde R<n>` (low-fi: `--phase 3b --runde L<n>`).
- No commit (only at phase end, README principle 13); no Figma version – the critique only changes comments.
- To the designer: summary (top 5), pointer to the comments in Figma, next step = reply in Figma, then `dops-review` in a **new** session.
