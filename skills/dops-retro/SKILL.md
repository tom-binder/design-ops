---
name: dops-retro
description: "Project retrospective for design-ops: evaluates the designer's feedback (inbox, conversation) and all review rounds of a project with numbers, finds causes and repeat offenders, derives measures for the system and checks the effect of earlier measures. Use for \"retro\", \"retrospective\", \"project wrap-up\", \"feedback on the system\", \"Retro\", \"Projektabschluss\", \"Feedback zum System\"."
---

# dops-retro – project retrospective

## Goal
Experience becomes an **evidenced** system improvement. Not a list of impressions, but numbers → causes → measures → effectiveness check.

## Load
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — system files (skills, `knowledge/`, `AGENTS.md`) in English; FB files, RETRO files and chat in the user's language (`chat_language`); `CHANGELOG.md` in English; identifiers per `$DOPS_HOME/knowledge/identifiers.md`.
**Prerequisites:** `python3 "$DOPS_HOME/bin/dops-doctor.py" --skill dops-retro` – if something is missing, ask the designer and only after consent run `--fix --only <id> --yes` (AGENTS.md → Prerequisites).
1. `$DOPS_HOME/feedback/README.md`, `inbox.md`, open `FB-*.md` (status ≠ effective), latest `RETRO-*.md`
2. Project: `STATUS.md` (log), `reviews/R*.md`, `docs/decisions/` (origin), `reviews/retro-notes.md` (observations from the sessions, written by `dops-handoff`). Comments, stories and times are read by `retro-data.py` (step 2) – open single threads only when their context is needed
3. `$DOPS_HOME/CHANGELOG.md` (which measures since the last retro)

**Where results go:** if `$DOPS_HOME/vendor.json` exists, this is a project with its own copy of design-ops (FB-017). Then:
- Read and write feedback in the **project's** `feedback/` (`inbox.md`, `FB-<project>.md`, `RETRO-<project>.md`), never in `$DOPS_HOME`. Leave out the numbers – `dops-improve` assigns them when taking over.
- The system's FB files and `CHANGELOG.md` are not available: skip step 6 unless the designer names the earlier measures.
- Steps 7–8 end with **approved proposals** in `RETRO-<project>.md`; step 9 (implementing) happens in the design-ops repo with `dops-improve`. Tell the designer this, with the path of both files.
- Check with `python3 "$DOPS_HOME/bin/check-md.py" --fix .`

Otherwise (design-ops repo) the paths below apply as written.

## Procedure
1. **Take in feedback:** save the designer's statements (conversation + inbox) verbatim → `FB-<nnn>-<project>.md`, one point per criticism, ID `FB-<nnn>.<k>`. Empty the inbox afterwards.
2. **Count with the script, not by hand** (FB-021), in the project folder: if the project comments in Figma and the token is available, first `python3 "$DOPS_HOME/bin/figma-comments.py" list --all --json reviews/final-comments.json --out reviews/final-comments.md` (otherwise later replies are missing and the round numbers are too low). Then `python3 "$DOPS_HOME/bin/retro-data.py" . --init` – merges Figma and pinpoint comments, stories, DDRs and times, and adds every designer thread to `reviews/retro-causes.tsv`.
3. **Classify by cause** (not by prefix): fill the code column for **every** row of `reviews/retro-causes.tsv`; keep rows that already have a code. Codes:
   A execution error (alignment, spacing, line, overlap, rendering) · B component API · C missing states/edge cases · D design judgement · E content/wording/data · F presentation · G concept/logic.
   When unclear, read the context (element, reply); present borderline cases to the designer.
4. **Find repeat offenders:** give threads of the same error class the same short slug in the pattern column (e.g. `row-alignment`); same error class ≥ 2× → indicates missing verification or a fix outside the main component.
5. **Metrics:** `python3 "$DOPS_HOME/bin/retro-data.py" . --out reviews/retro-data.md [--compare <RETRO file of the previous project>]`. `classified_pct` must be 100. Copy the block between `<!-- retro-data:start v1 -->` and `<!-- retro-data:end -->` **unchanged** into the RETRO file: the fixed keys make projects comparable. Read "Most rounds" and "Hot spots" first – that is where work was repeated. If the report says the rounds rest on only part of the threads, say so and draw no conclusion from them.
   **Sessions:** use `reviews/retro-notes.md` as additional evidence for causes; never search raw chat logs.
5a. **Cost alongside quality:** `python3 "$DOPS_HOME/bin/dops-time.py"` in the project → hours per phase (wall clock / active), plan vs. actual from `STATUS.md`, hours per review round, comments per hour. If `zeit.log` is missing: estimate the duration from the log and mark it as an estimate.
5b. **Rule audit:** `python3 "$DOPS_HOME/bin/rule-audit.py" --projekt <project> [--projekt <previous project>]` → propose candidates with a citation in a second project for **promotion** (remove `[Candidate]`); present rules never cited across two projects as **removal candidates**; report duplicates and load-weight warnings.
6. **Effectiveness of earlier measures:** for each measure of the last retro check the target metric by its key (e.g. `cause_A_pct` < 5) in the `--compare` column → FB status effective or needs sharpening. Without a comparable block on both sides the status stays open.
7. **Derive measures:** exactly one measure per cause with its location in the system (skill, rubric, template, script, house principle). Priority: **measure instead of admonish** (script/check before text rule). Recurring design judgements (D) as a house principle with **`[Candidate]`** (rule budget: regular only with evidence from ≥ 2 projects).
8. **Present to the designer:** metrics + list of measures, obtain approval – open questions and measure variants as an interactive questionnaire (questionnaire tool, recommendation first). Only then implement.
9. **Implement** (after approval): bump the version, CHANGELOG with FB-IDs, FB status "Measure implemented (version)".

## Result
- `feedback/FB-<nnn>-<project>.md` (the designer's statements, status per point)
- `feedback/RETRO-<nnn>-<project>.md` (metrics, **cost per phase**, classification, repeat offenders, rule audit, measures, target metrics for the next project as `retro-data` keys)
- Before commit: `python3 "$DOPS_HOME/bin/check-md.py" --fix "$DOPS_HOME"`
