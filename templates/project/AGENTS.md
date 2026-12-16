# {{PROJECT_NAME}} – project loader

Applies to every AI tool (Claude Code imports this file via `CLAUDE.md`). This project follows the **design-ops** process. `$DOPS_HOME` = `{{DOPS_HOME}}` in this project folder: a versioned copy of design-ops, so the project runs without the design-ops repo. The variable is not set in the shell – put the path in, and run commands from the project root.
If chat and repo disagree, the repo wins.

## Required reading at session start (in this order)
1. `STATUS.md` – current phase, next step, open questions
2. The handoff referenced in `STATUS.md` under "Last handoff" (if any)
3. `docs/CONTEXT.md` – domain glossary; use terms exactly as defined
3a. Design profile from `STATUS.md` → `profile`: apply the core `$DOPS_HOME/knowledge/house/` + only the selected `knowledge/profiles/*`
3b. Fidelity path and design system from `STATUS.md` → `fidelity`, `design_system`: they determine the phase sequence (3b low-fi yes/no, Figma or code) and whether an external library is used
4. Phase-specific: the files listed in `STATUS.md` under "Relevant artefacts"

Do not read everything up front. Only what the current phase needs.

## Language
- Resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` (project `STATUS.md` → `language` overrides the user setting).
- **Chat** in `chat_language`. **Project documents, Figma comments, labels and annotations** in `docs_language`, with its date and number format (`date_format`, `decimal_separator`). **Product UI copy** in the UI language from `docs/02-prd.md`.
- Skills and knowledge are English; translate what you write for people. **Identifiers stay English** (`$DOPS_HOME/knowledge/identifiers.md`): Figma pages and properties, table columns marked `identifier`, markers `[ASSUMPTION]`, `[TBD]`, frontmatter keys, IDs.
- Template files still in English when the project starts → translate headings and guidance into `docs_language` once (`dops-grill` does this), keeping identifiers.

## Working rules
- Every phase ends with an updated artefact **and** an updated `STATUS.md`.
- Non-trivial design decision → DDR in `docs/decisions/` (template `_template-ddr.md`), referenced by path in the artefact; then `python3 "$DOPS_HOME/bin/ddr-index.py" docs/decisions --apply`.
- No duplicated content: refer to existing artefacts by path.
- Do not invent terms outside `docs/CONTEXT.md` – add new terms there.
- Mark assumptions explicitly as `[ASSUMPTION]`, gaps as `[TBD]`.
- **Prerequisites** (skills, MCP servers, plugins): `python3 "$DOPS_HOME/bin/dops-doctor.py" [--skill <name>]`. If something is missing: set up own skills without asking (`--fix --only dops-skills`); MCP servers and plugins **only after the designer agrees** (questionnaire), then `--fix --only <id> --yes`; never create tokens/secrets – show the command for the designer to run. `start.command` checks this at start (once per 24 h).
- **Optional tools** (e.g. `pinpoint` for comments on coded designs): design-ops works without them. Only when a step needs one and `python3 "$DOPS_HOME/bin/dops-doctor.py" --only <id>` reports it missing: tell the designer in one sentence what it does and what it costs (install command, size), ask (questionnaire, recommendation first), and only after a yes run `--fix --only <id> --yes`. Without it, use the fallback the skill names (for `pinpoint`: the designer comments in chat with screenshot and element description; AI findings stay in the report) – never block the phase.
- **Decisions as a questionnaire** (`$DOPS_HOME/README.md` principle 12): two or more open decisions → interactive questionnaire (the agent's questionnaire tool, otherwise a numbered list), recommendation first; never decide unanswered points yourself – ask again.
- **Nothing is "done" without measurement:** check Figma changes with `figma-structure-audit.js` / `figma-visual-audit.js`, slide changes with `figma-check-prototype.js` (all in `$DOPS_HOME/bin/`).
- Adjust components only via properties; an override is needed = extend the component API.
- **Build stage** from `STATUS.md` → `build_stage` (1 flat until the freeze, 2 full afterwards) and **responsive widths** (FILL/HUG, FIXED only ≤ 48 px or justified) – `$DOPS_HOME/knowledge/rubrics/component-architecture.md`.
- **Next phase in a running session:** when the designer says "next phase" / „nächste Phase“ (typically after `/clear` in a live session, env `DOPS_LIVE`), run `python3 "$DOPS_HOME/bin/dops-start" --in-session` and treat its output as the designer's first prompt – it archives `prompts/next.md` and logs the start like `start.command`.
- **Time:** start sessions via `start.command` (logs the start in `zeit.log`); at session end `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase <phase>` (skills do this when they finish).
- **Save points** (`$DOPS_HOME/README.md` principle 13): git commit only **at phase end** ("Phase <n>: …", phase 7 at the freeze). Every session that changes Figma ends with a **named Figma version** (Figma MCP tool `save_file_version`, "<phase/round> · <short>"; `figma.saveVersionHistoryAsync` inside `use_figma` does nothing); before big rebuilds also "… · before". Put the title in the log line of `STATUS.md`. If the project has a git remote (`git remote`), push after each phase commit (`git push`).
- Before every commit: `python3 "$DOPS_HOME/bin/check-md.py" --fix .` (frontmatter YAML, blank lines before tables). Quote frontmatter strings containing `:`, `"` or `,`; in text use the typographic quotes of `docs_language` (`quotes`).

- **System copy** (`$DOPS_HOME`): never edit files there, the next update would stop on them; wishes for the system → `dops-feedback`. Update only when the designer asks, between two phases: `python3 "$DOPS_HOME/bin/dops-vendor.py" --update`, then read what changed and commit it separately ("design-ops <old> → <new>"). Version: `--status`.

## Skills
- Research (domain, competitors, screens): `dops-research` – before phase 1 or when needed
- Phases 1–2: `dops-grill`
- Phase 3a flow skeleton + key-screen choice (`fidelity: hifi`/`code`) and phase 3 full flows/slices: `dops-slices`
- Phase 3b low-fi (only `fidelity: lofi-hifi`): `dops-wireframe`, rounds `L<n>` with `dops-critique` (scope `lofi`) → `dops-review`
- Phase 4: `dops-moodboard` (asks where the moodboard lives: `STATUS.md` → `moodboard`)
- Phase 4a key screens / design direction (`hifi`/`code`; optional `lofi-hifi`): `dops-keyscreens`, rounds `K<n>`
- Phase 7 refinement: `dops-critique` (reviewer, own session) → `dops-review` (implementer, own session); comment convention `reviews/README.md`; tools `$DOPS_HOME/bin/figma-comments.py` (Figma) and `pinpoint` (coded designs, `reviews/pinpoint.json`; agents never set `resolved`); knowledge base `$DOPS_HOME/knowledge/INDEX.md`
- Project end: retro with `dops-retro`; process feedback in between: `python3 "$DOPS_HOME/bin/dops-feedback" "…"` (collects in this project's `feedback/inbox.md`)
- Phase transition / context full: `dops-handoff`
- More per phase: see `$DOPS_HOME/README.md`
