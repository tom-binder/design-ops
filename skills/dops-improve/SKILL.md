---
name: dops-improve
description: "Improves the design-ops system itself: processes the designer's feedback from feedback/inbox.md, FB files or the prompt, assigns causes, proposes measures and implements them after approval – with version, CHANGELOG and FB status. Use in the design-ops repo for \"process feedback\", \"improve the system\", \"work through inbox\", \"Feedback einarbeiten\", \"System verbessern\", \"Inbox abarbeiten\"."
---

# dops-improve – improve the system within the system

## Load
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — system files (skills, `knowledge/`, `AGENTS.md`) in English; FB files and chat in the user's language (`chat_language`); `CHANGELOG.md` in English; identifiers per `$DOPS_HOME/knowledge/identifiers.md`.
`CLAUDE.md` (rules), `README.md`, `CHANGELOG.md`, `feedback/README.md`, `feedback/inbox.md`, open `feedback/FB-*.md`, `knowledge/INDEX.md`.

## Procedure
1. **Collect input:** inbox entries, open FB points and wishes from the prompt. Per entry: project, date, wording. Projects with their own copy (`.design-ops`, FB-017) keep feedback in their own `feedback/` (`inbox.md`, `FB-<project>.md`, `RETRO-<project>.md`): when the designer names such a project, read it there, take it over with the next free numbers, and note the project's version (`.design-ops/VERSION`). Leave the project's files unchanged.
2. **Record:** new points as `feedback/FB-<nnn>-<short-name>.md` (template: existing FB files), one point per concern (`FB-<nnn>.<k>`), status open. Remove adopted inbox lines from `inbox.md`.
3. **Assign the cause:** where in the system does the problem arise? (phase · skill · rubric · profile · template · tool · missing entirely). For project feedback, read the evidence in the project (review logs, comments).
4. **Propose measures** – table: FB-ID · measure · location · kind (text rule / check script / template / skill) · version bump · affected projects. Priority: make it measurable. **Rule budget:** a new rule only with evidence from ≥ 2 projects or a norm, otherwise `[Candidate]`; run `python3 bin/rule-audit.py` beforehand (duplicates, load weight). Open points (one question per point, recommendation first) as an interactive questionnaire (questionnaire tool, up to 4 per round; README principle 12); follow up on unanswered ones, do not decide yourself. **Wait for approval.**
5. **Implement:** change files; IDs stable; respect the core/profile split; check scripts syntactically (`node --check` or `python3 -m py_compile`).
6. **Document:** `VERSION` + `README.md` (version/date), `CHANGELOG.md` with FB-IDs, FB status → "Measure implemented (<version>) – effectiveness open" (in the FB file's language), `knowledge/INDEX.md` if needed.
7. **Close:** `python3 bin/check-md.py --fix .`; after knowledge changes `python3 bin/rule-audit.py` (no duplicates, no load-weight warning); for new skills `./install.sh`; commit `<version>: <short description> (FB-…)`. To the designer: what was changed, which projects could be retrofitted (projects with their own copy: `python3 .design-ops/bin/dops-vendor.py --update`).

## Limits
- No changes to project repos without an explicit request – only offer retrofitting.
- Only `dops-retro` sets "effective" (with numbers from a project).
