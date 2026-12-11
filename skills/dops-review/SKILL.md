---
name: dops-review
description: "design-ops refinement phase – runs a review round: collects Figma comments (designer and [AI-…] findings) and the critique report, builds a triage table, implements in the design after confirmation, updates stories, DDRs, glossary, content and DESIGN.md, and replies in Figma. Use for \"review round\", \"work in comments\", \"Refinement R<n> implementation\", \"Review-Runde\", \"Kommentare einarbeiten\", \"Refinement R<n> Umsetzung\"."
---

# dops-review – review round (implementer)

> **Low-fi rounds** (phase 3b, `fidelity: lofi-hifi`): same procedure with round `L<n>`, log `reviews/L<n>.md`; measure only structure (`figma-structure-audit.js` for `Wireframe Kit`/`Screens`) and state coverage (`figma-state-coverage.js`); stop criterion: no open findings with severity ≥ 3 in F, Z, H, K – then phase 4 instead of design freeze.

## Load
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents (review log, stories, DDRs) and Figma text (replies, labels) in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`.
**Prerequisites:** `python3 "$DOPS_HOME/bin/dops-doctor.py" --skill dops-review` – if something is missing, ask the designer and only after consent run `--fix --only <id> --yes` (AGENTS.md → Prerequisites).
1. Project: `STATUS.md`, `AGENTS.md`, `reviews/README.md` (prefixes, reply format), `reviews/R<n>-findings.md` (if present), Figma way of working from `design/README.md` + `design/figma/state.json` (gotchas).
2. Fetch comments fresh: `python3 "$DOPS_HOME/bin/figma-comments.py" list --out reviews/R<n>-comments.md --json reviews/R<n>-comments.json`
   **Coded designs** (`fidelity: code`, key screens as HTML, or a project with `reviews/pinpoint.json`): `pinpoint list --out reviews/R<n>-comments.md --json reviews/R<n>-comments.json` – `pinpoint` (code comment tool, schema `pinpoint/1`; store `reviews/pinpoint.json`), same table shape; the No. is pinpoint's `#<n>`. Designer reviews in the browser via `pinpoint serve --target <dev-port>` (or `--dir <folder>`). pinpoint is optional (template `AGENTS.md` → Optional tools): if missing, inform and ask; fallback without it: comments in chat with screenshot and element description.
3. **`reviews/regressions.md`** – error classes that have been reported before; re-measured in **every** round.
4. Knowledge base only targeted: the rubric sections named in the finding (`$DOPS_HOME/knowledge/`).

## 1. Triage
One table over **all** open points (designer comments + AI findings + replies in AI threads); headers and content in `docs_language`:

| No. | Source (comment ID / finding ID) | Prefix | Severity | Element | Assessment | Proposal | Affected docs | Mode |
|---|---|---|---|---|---|---|---|---|

**No.** = the number Figma shows on the comment (`#17`, column "# Figma" in the export of `figma-comments.py`); points without a Figma comment use their finding ID (`R4-002`). No separate running number – the same number in chat, triage, questionnaire and review log (FB-009.4).

**Mode** according to the agreed autonomy:
- `direct` – designer comment `D:`/`C:` with an unambiguous wish; AI finding D/C with severity ≤ 2 and an unambiguous solution; `M:` (only document/synchronise, never revert).
- `decided` – AI thread in which the designer has replied ("A", "no, because …").
- `present` – `L:`, `E:`, `?:`, unclear cases, everything with severity 4 without a reply.
- `defer` – severity 1, outside the time budget, after design freeze.

Designer prefixes without brackets (`D:`, `D!:`, `?:` – the earlier notation `[D]` means the same); AI findings with `[AI-…]` (older threads: `[KI-…]`). Answer `?:` first (in chat), then present the batch. **Decisions as a questionnaire** (principle 12): ask all `present` points and correction requests as an interactive questionnaire – one question per point with the options from the triage (recommendation first), up to 4 per round. Do not decide unanswered points yourself: follow up or `defer`. **The designer confirms the batch as a whole** or corrects individual rows. Implement nothing before that except `direct` points, if the designer has explicitly allowed it.

## 2. Implement
- **Before version:** before the first change save a version with the Figma MCP save-version tool (`save_file_version`: file key, title, description) – title "R<n> · before" (low-fi "L<n> · before"); before expanding to stage 2 "Build stage 2 · before" (titles in `docs_language`).
- **Architecture first:** if there are open `KA` findings (component architecture), componentise **before** all other fixes (target structure `knowledge/rubrics/component-architecture.md`, according to `STATUS.md` → `build_stage`): at stage 1 only atoms/molecules and shared organisms without slots, at stage 2 extract missing organisms/templates → screens as component sets on page `Screens` → slice pages show instances → screenshot comparison before/after (no visual change). Afterwards fixes **in the main components**, never in instances. While doing so switch widths to FILL/HUG where `fixedWidth` hits (KA11).
- **Expand to stage 2** (once, after the design freeze, before phase 8): extract organisms and templates with slots, switch screen variants to them, screenshot comparison before/after (no visual change), structure audit with raised `MAX_DEPTH`; `STATUS.md` → `build_stage: 2`. Confirm with the designer first.
- **Order:** source before derivation. Token/component change first in `docs/DESIGN.md` (+ `docs/tokens.json`), then Figma variables/components, then screens.
- **Figma:** `use_figma` following project conventions (prelude, lookups by name, component properties instead of detaching). Check a screenshot after each block of screens.
- **Update docs** (never silently):
  - new/changed requirement → acceptance criterion in `docs/stories/S*.md`
  - changed fundamental decision → new DDR per `_template-ddr.md` (frontmatter `area`, `affects`, `summary`, `supplements`/`supersedes`; German keys in older projects are read too), old DDR `status: superseded`; then `python3 "$DOPS_HOME/bin/ddr-index.py" docs/decisions --apply`
  - new term → `docs/CONTEXT.md`; copy → `docs/05-content.md`
  - resolved open question → remove from `STATUS.md` → Open questions, document the decision
- Adopt and document the designer's `M:` changes, never overwrite them.

## 3. Verify – measure, do not report
**No ✓ without measurement.** A point counts as implemented only when the matching check is green (origin: FB-001.1/.2, RETRO-001 repeat offenders).
- **Structure:** `$DOPS_HOME/bin/figma-structure-audit.js` (read-only, `use_figma`) for "Components" and "Screens" – no **new** hits for `noAutoLayout`, `absoluteChild`, `overlapTop`, `overlapInside`, `instanceDepth` (stage 1); override ratio and `fixedWidthQuote` not increased.
- **Visual:** `bin/figma-visual-audit.js` for the changed Pages variants – `misaligned`, `offScale`, `unbound` without new hits.
- **Presentation changed?** `bin/figma-check-prototype.js` → `ok: true`. Otherwise the round is not done.
- **Regressions:** re-check every error class from `reviews/regressions.md` at all occurrences. If the designer reports an error class for the second time, add it there (class · check · first occurrence).
- Fixes always in the **main component**; afterwards spot-check all instances via screenshot, the reported spot completely.
- Screenshot of every changed frame against the proposal.
- Re-run the affected consistency checks (`rubrics/consistency.md` K1–K7) for changed spots.
- Calculate contrast on colour changes.

## 4. Reply in Figma
Exactly one reply per thread (`figma-comments.py reply --comment-id <id> --message "<text>"`), written in `docs_language` (examples in English):
- `✓ implemented – <what> · <DDR/story reference>`
- `↷ deferred – <reason> (review log R<n>)`
- `✗ not implemented – <reason>`
The API cannot resolve threads – the designer resolves them in Figma (or leaves them open if they disagree).
**Coded designs:** `pinpoint reply <n> "<text>" --status implemented` (deferred/not implemented: no status, or `--status question` when waiting for the designer). Never set `resolved` – the designer checks `implemented` pins in the browser and resolves them.

## 5. Wrap-up
- `reviews/R<n>.md` (in `docs_language`): triage table with results, changed frames, changed documents, open points, **measurement results (structure, visual, prototype chain if applicable)**.
- **Check the stop criterion:** open findings with severity ≥ 3? → recommend the next round (`dops-critique` in a new session); otherwise propose a **design freeze**.
- `python3 "$DOPS_HOME/bin/check-md.py" --fix .` – must report "OK" (frontmatter YAML, blank lines before tables).
- **Figma version** (README principle 13): the Figma MCP save-version tool (`save_file_version`: file key, title, description) – "R<n> · implementation" (low-fi "L<n> · implementation"; in `docs_language`), title into the log line.
- Time: `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase 7 --runde R<n>` (low-fi: `--phase 3b --runde L<n>`).
- `STATUS.md` (phase, log, freeze entry if applicable). **Commit only at phase end** (README principle 13): at design freeze "Phase 7: Refinement R1–R<n>, freeze" (low-fi: after the last L round "Phase 3b: …"); then also the Figma version "Freeze".
