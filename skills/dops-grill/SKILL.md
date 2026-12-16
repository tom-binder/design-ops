---
name: dops-grill
description: "Design discovery interview (design-ops phases 1–2). Questions the designer relentlessly about scope, audience, roles, domain and product requirements until every decision branch is resolved, and keeps 01-brief.md, CONTEXT.md and 02-prd.md updated. Use for \"grill me\", project start, kickoff, unclear briefing, \"Projektstart\", \"Briefing unklar\", \"Discovery\"."
---

# dops-grill – design discovery interview

Fork of the idea behind Matt Pocock's `grill-me` / `grill-with-docs`, tailored to product design.

## Goal
Build shared understanding before anything is designed. The result is reliable artefacts, not a conversation transcript.

## Preparation
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents and Figma text in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`.
1. Read `STATUS.md`, `docs/00-briefing.md`, existing `docs/01-brief.md`, `docs/CONTEXT.md`, `docs/02-prd.md` and `docs/research/*.md` (if present: summary, feature matrix, "Questions for interview and PRD").
1a. **Offer research** if the domain is new or no `docs/research/` exists: in the questionnaire "First `dops-research` (desk research content + screens)?" – recommend yes for an unknown domain. Without research: mark assumptions about standards as `[ASSUMPTION]`.
1b. **Localise the project skeleton (once):** if the human-facing template files are still in the template language (English) and `docs_language` differs, translate them into `docs_language` – `docs/*.md`, `reviews/README.md`, the headings of `STATUS.md`, `handoffs/_template.md`. Keep every identifier unchanged (`$DOPS_HOME/knowledge/identifiers.md`: frontmatter keys, story section `## Screens & States`, table columns such as `Screen` · `States` · `Excluded`, `Image`, `Plan h` · `Actual h (clock/active)`, markers, comment prefixes, IDs, file names).
1c. **Project remote (once, FB-010.3):** if `git remote` is empty, ask in the questionnaire "Private GitHub repo as off-site backup?" (recommend yes). Yes → check `python3 "$DOPS_HOME/bin/dops-doctor.py" --only github`; signed in → `gh repo create <slug> --private --source . --remote origin --push`; otherwise show the designer `brew install gh && gh auth login` to run themselves and ask again at the phase-end commit. Never make a project repo public.
1d. **Existing material (first question to the designer, before 1a; FB-019):** "What already exists, and where?" – designs (Figma links), design system or brand guidelines, product documents (manual, specification, research, user feedback), a live product or predecessor. Ask only for what `docs/00-briefing.md` does not answer; "nothing" is a valid answer. For existing designs also clarify their status: binding basis · starting point that may change · reference only. Record links and status in `docs/01-brief.md` → Context & constraints, the Figma link also in `STATUS.md` → Figma file. Read the material read-only before deriving the decision tree; if access fails, say so, note it under open questions in `STATUS.md` and continue the interview.
2. Internally derive a **decision tree** from the briefing: which questions must be answered so that flows and screens become unambiguous?
3. Show the designer the tree in 5–8 lines (topic blocks + order), then start.

## Topic blocks (default order, adaptable)
1. **Mandate & success** – Who judges the result, and by what? What is a good result in the available time? Time budget **per phase** as "Plan h" in the phase table of `STATUS.md` (actual times are recorded by `bin/dops-time.py`).
2. **Organisation & roles** – Which roles exist, who may see/do what, where are thresholds (e.g. amounts, categories)?
3. **Domain & status model** – core objects, life cycle, status transitions, exceptions.
4. **Context of use** – frequency, device, environment, prior knowledge, pain points today.
5. **Platform & devices** – desktop/web/mobile, responsive strategy, integrations.
5a. **Design profile** – What stance does the product need? Propose profiles from `$DOPS_HOME/knowledge/house/README.md` (e.g. `business-app`, `expressive`, mixed per area), justify the recommendation; result in `STATUS.md` → frontmatter `profile`. Tell the designer: references for the moodboard can be collected from now on – in Figma (page `Moodboard`) or in `docs/moodboard/` (phase 4, `dops-moodboard` asks where it is kept: `moodboard: both · tool · vault`).
5b. **Fidelity path** – How do we get from structure to result? Three paths with a recommendation:
   - `lofi-hifi` – phase 3b low-fi wireframes (`dops-wireframe`) with their own rounds, then hi-fi without rebuilding. **Recommend** if structure, flows or states are uncertain, several roles are involved, or stakeholders should have a say early.
   - `hifi` – no low-fi: after a flow skeleton (3a) the direction is fixed on 2–3 key screens (phase 4a, `dops-keyscreens`), then full flows and slices. If the structure is clear (known pattern, small product) or the time budget is very tight.
   - `code` – wireframes and screens in code. If the result will be code anyway and Figma would only be an intermediate step. State the gap openly: Figma check scripts do not apply, code check tools are on the roadmap.
   Result: `STATUS.md` → `fidelity`; adjust the phase table (3b only for `lofi-hifi`, optional for `code`; 3a and 4a for `hifi`/`code`, optional for `lofi-hifi`). Sequences: README → "Fidelity path".
5c. **Design system** – existing DS (which one) or custom? Method `$DOPS_HOME/knowledge/methods/design-system-choice.md`: derive target environment and longevity from blocks 1/5, rate 2–3 candidates + "custom", justify the recommendation. Result is **provisional**: `STATUS.md` → `design_system: "<name> (provisional)"` (in `docs_language`); `dops-slices` decides finally after the coverage check (DDR).
6. **Feature scope** – must/should/could, deliberate non-goals.
7. **Risks & assumptions** – What is guessed? What would be expensive to guess wrong?

## Interview rules
- **One question per message.** Where useful, 2–4 suggested answer options with a recommendation and a short reason – then as an interactive questionnaire (questionnaire tool, recommendation first). Independent small decisions within a block may be bundled (up to 4 per round); follow up on unanswered ones, do not decide yourself.
- Do not only ask: contribute **proposals, counter-positions, industry patterns**. Name weak assumptions.
- Do not accept answers that contradict each other – point out the contradiction and have it resolved.
- When the designer says "don't know": propose a plausible assumption, mark it `[ASSUMPTION]`, move on.
- Respect the time budget: prioritise questions by leverage. Do not go deep on what does not change flows/screens.
- **Product UI language:** ask the designer in the PRD block (block 6) which language(s) the product UI uses; record it in `docs/02-prd.md`. It can differ from `docs_language`.

## Continuous writing
After each completed topic block (not after every question), in `docs_language`:
- Update `docs/01-brief.md` (blocks 1, 4, 7, scope).
- Update `docs/CONTEXT.md`: new terms, roles, status model. Pin terms down immediately – synonyms go into the "Do not use" column.
- Update `docs/02-prd.md` (blocks 2, 5, 6; role/permission matrix; product UI language).
- Create/update `docs/01-personas.md` (block 4): personas as people with context, goals, frustrations, design implications; mark status proto vs. validated.
- Non-trivial decision → DDR in `docs/decisions/`.
- Short confirmation to the designer: which files, which sections.

## Wrap-up
- Check: is every branch of the decision tree answered or deliberately marked `[ASSUMPTION]`/`[TBD]`?
- `STATUS.md`: phases 1 and 2 set to completed (status value in `docs_language`), `fidelity` and `design_system` set, next step per `fidelity` – `hifi`/`code`: "Phase 3a (flow skeleton, key screens) with `dops-slices`"; `lofi-hifi`: "Phase 3 with `dops-slices`" – log entry.
- Time: `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase 2` (only when the session ends, otherwise after phase 3a/3 with `--phase 3a` or `--phase 3`).
- Commit (phase end, README principle 13): `python3 "$DOPS_HOME/bin/check-md.py" --fix .` → "OK", then "Phase 1–2: brief, CONTEXT, PRD".
- **Do not clear the context.** Phase 3a (`hifi`/`code`) or 3 (`lofi-hifi`) follows in the same session. **Do not cut full flows and slices before the direction approval** on `hifi`/`code` (FB-014).
