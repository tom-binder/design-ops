# design-ops

AI-assisted system for developing digital product designs.
Phase model following Matt Pocock's pattern: interview → specification → vertical slices → fresh execution sessions → handoff documents.

**Version:** 1.7.2 · **Updated:** 18.12.2026 · **Owner:** Tom Binder · **Language:** English (German edition: `README.de.md`)

![Phase model: Discover, Direction, Build, Refine, Present – with handoffs between sessions and three fidelity paths](docs/images/phases.png)

## At a glance

design-ops turns an AI coding agent (Claude Code, Antigravity …) into a design partner that works in phases: it interviews you until the brief holds, writes the PRD, fixes the visual direction on a few key screens, builds screens in Figma or code, critiques them against rules and your own documentation, and prepares the presentation. Every phase leaves a document in the project repo, so any fresh session can pick up where the last one stopped.

- **Skills for every phase** – `dops-grill`, `dops-slices`, `dops-moodboard`, `dops-keyscreens`, `dops-wireframe`, `dops-critique`, `dops-review`, `dops-handoff` …
- **A knowledge base with rubrics** – house rules, profiles, heuristics; each rule has a source and a budget.
- **Check scripts instead of promises** – Markdown, Figma structure, states, prototype, references.
- **A system that learns** – feedback gets an ID, a measure, a version, and is checked again in the next project.

**Prerequisites are measured, optional tools stay optional.** `dops-doctor` checks what a skill needs and sets up only what you agree to:

![dops-doctor checks the prerequisites for the dops-review skill](docs/images/doctor.png)

**Comments where the design lives.** Figma comments for Figma designs; for designs in code the optional [pinpoint](https://github.com/tom-binder/pinpoint) puts pins straight into the browser – with the same prefixes, statuses and review chain. Without it, comments go through chat.

![pinpoint on a coded design: pins on elements, a thread with the agent's reply marked as implemented](docs/images/review-code.png)

---

## Principles

1. **One artefact per phase.** Every phase ends with a document that describes the current state so that a fresh AI session can continue without prior knowledge.
2. **The repo is the source.** Chat histories are ephemeral. What is not in the repo does not exist.
3. **Reference, don't duplicate.** Handoffs point to the PRD, CONTEXT and DDRs by path – they do not copy content.
4. **One thinking phase, one context window.** Discovery and the first structure run in one uninterrupted session: phases 1–3 (`lofi-hifi`) or 1–3a (`hifi`/`code`); then handoff #1. On `hifi`/`code` moodboard and key screens get their own session up to the direction approval (handoff #2), then full flows and slices.
5. **One session per slice.** During execution (phase 6) every slice gets a fresh session with the PRD + slice file.
6. **Structure before styling, direction before volume.** IA and flows come before the visual design of the whole. On `hifi`/`code` a flow skeleton is enough to fix the design direction on 2–3 key screens (phase 4a) – full flows, slices and screens follow on a language that has been approved (FB-014).
7. **Everything is a component (Atomic Design).** Screens are components; presentation and prototype use instances. Structure grows in **two build stages**: flat until the freeze (tokens, atoms, molecules, screens with auto layout, at most 3 instance levels), full afterwards (organisms, templates, slots). Widths follow the container or the content (FILL/HUG). Target structure: `knowledge/rubrics/component-architecture.md`.
8. **DESIGN.md is the source, Figma is derived.** Tokens flow DESIGN.md → Figma variables, never the other way round (drift protection).
9. **Keep Markdown clean:** a blank line before every table; frontmatter is valid YAML – checked with `bin/check-md.py` before every commit. Always quote string values containing a colon, comma or special characters (Obsidian/Dataview break otherwise).
10. **Decisions are visible.** Every non-trivial design decision → Design Decision Record (DDR).
11. **System and project are separate.** Project specifics belong in the project repo. Process improvements flow back into `design-ops` via commit + CHANGELOG.
12. **Decisions as a questionnaire.** When two or more decisions are pending (triage, measures, variants, open questions), the agent automatically asks them as an interactive questionnaire (the agent's questionnaire tool, see "AI tools": up to 4 questions per round with 2–4 options, the recommendation first marked "(recommended)", free text always possible; more items → several rounds). The agent does not decide unanswered items itself – it asks again or keeps them open. Without a questionnaire tool: a numbered list with one recommendation per item.
13. **Save points.** Git commit in the project **at the end of each phase** (title "Phase <n>: …"; phase 7 at the design freeze) – in the `design-ops` system per version. In Figma a **named version** at the end of every session that changed Figma, and as a "before" version ahead of major rework (Figma MCP tool `save_file_version`, title "<phase/round> · <short>", description with the last commit; `figma.saveVersionHistoryAsync` inside `use_figma` does nothing); title in the log line of `STATUS.md`. Remote backup: the system in a private GitHub repo (pushed per version) plus a cleaned public edition (`bin/dops-export-public.py`); projects optionally in a private repo (`dops-grill` asks), pushed after each phase commit.
14. **Language-neutral.** What the AI reads is English (skills, `AGENTS.md`, knowledge base); chat, project documents, Figma texts and script output are in the configured language (`bin/dops-config.py`: OS language → `~/.config/design-ops/config` → project `STATUS.md` → `language`). Identifiers read by scripts are English and fixed; German names remain valid as aliases – `knowledge/identifiers.md`.

---

## Phase model

| Phase | Goal | Artefact(s) | Skills |
|---|---|---|---|
| 0 Setup | Create the project from the template | `AGENTS.md`, `STATUS.md` | `new-project.sh` |
| 1 Discovery | (optionally desk research first: domain, vendors, standard features, search intents, screens) · clarify scope, audience, roles, domain | `docs/research/`, `docs/01-brief.md`, `docs/CONTEXT.md`, `docs/01-personas.md` | **`dops-research`**, `dops-grill`, `design:user-research` |
| 2 Product definition | Requirements, platform, role/permission matrix, status model | `docs/02-prd.md` | `dops-grill` (continued), `product-management:write-spec` |
| 3a Flow skeleton – fidelity path `hifi`/`code` | IA in a few lines, core flows as a list, **choice of 2–3 key screens** covering the visual vocabulary | `docs/03-flows.md` → Key screens | `dops-slices` (mode 3a), `methods/key-screens.md` |
| ↳ Handoff #1 (`hifi`/`code`) | Clear the context | `handoffs/H1-*.md` | `dops-handoff` |
| 3 Flows & slices (`hifi`/`code`: after 4a) | User flows, IA, prioritised vertical slices | `docs/03-flows.md`, `docs/stories/S*.md` | `dops-slices` |
| ↳ Handoff #1 (`lofi-hifi`) · #3 (`hifi`/`code`) | Clear the context | `handoffs/H1-*.md` | `dops-handoff` |
| 3b Structure (low-fi) – only fidelity path `lofi-hifi` | Greyscale wireframes with real terms, auto layout and components; screens as component sets with all states, flows as step sequences; rounds L1, L2 (critique without style rules); transition to hi-fi **without rebuilding** (same component names and variable roles) | Figma "Wireframe Kit", "Screens", "Flows"; `reviews/L<n>.md` | **`dops-wireframe`**, `figma-wireframe-kit.js`, `figma-state-coverage.js`, `dops-critique` (scope `lofi`) → `dops-review` |
| 4 Visual foundation | **Moodboard** (own references, or developed in dialogue with AI research, screenshots, Figma moodboard) → style analysis → values, colours, typography, spacing, effects, component rules | `docs/moodboard/`, `docs/DESIGN.md`, `docs/tokens.json`; where it lives: `STATUS.md` → `moodboard` (`both` default: design tool leads, vault minimum) | **`dops-moodboard`**, `frontend-design`, `design:design-system` |
| 4a Key screens – `hifi`/`code` (optional `lofi-hifi`) | **Design direction** on 2–3 key screens in hi-fi with real content; rounds K1–K3 via Figma comments; at the **direction approval** reconcile once: DESIGN.md final, direction DDR, PNG exports; screens are harvested in 5b/6 | Figma "Key Screens", `docs/key-screens/`, `docs/DESIGN.md` 1.0.0, `reviews/K<n>.md` | **`dops-keyscreens`**, `dops-critique` (optional) |
| ↳ Handoff #2 (`hifi`/`code`) | Clear the context | `handoffs/H2-*.md` | `dops-handoff` |
| 5 Content | UX copy, sample data, imagery | `docs/05-content.md` | `design:ux-copy` |
| 5b Component API | Define properties, variants, slots, variables and states for every component – **before** building; approval by the designer | `docs/DESIGN.md` → Component API | `rubrics/component-architecture.md` |
| 6 Screens | Build components **according to the API**, then screens by configuration – **build stage 1**: tokens → atoms → molecules → (shared organisms without slots) → pages (screens as component sets, auto layout, widths FILL/HUG); organisms, templates and slots only in stage 2 after the freeze | Figma library, page "Screens", slice pages with instances | `figma-use`, `figma-generate-library`, `figma-generate-design` |
| 7 Refinement | Rounds R1, R2 …: independent critique against rubrics + documentation, designer comments, triage, implementation, documentation updates | `reviews/R<n>-findings.md`, `reviews/R<n>.md`, updated stories/DDRs | `dops-critique` (reviewer, own session) → `dops-review` (implementer, own session) |
| ⛔ Design freeze | No open findings of severity ≥ 3; product screens change afterwards only for real defects; then **build stage 2** (organisms, templates, slots – without visual change) | Entry in `STATUS.md`, `build_stage: 2` | `dops-review` (build-out step) |
| 8 Presentation | Story, content and design of the presentation; requirements, personas, decisions, UX thinking; screens and detail views as **instances of the screen components** (live, without overrides); PDF export | Figma page "Presentation", PDF | `rubrics/presentation.md`, `figma-check-prototype.js` (mandatory) |
| 9 Prototype (optional) | Clickable core flow on the product pages | Figma prototype | – |

**Verification:** Nothing counts as done unless it is measured – structure, visual and prototype check scripts in `bin/`; repeatedly reported error classes are listed in `reviews/regressions.md` and checked every round.

**Fidelity path** – chosen in `dops-grill` block 5b, `STATUS.md` → `fidelity`:

| Path | Phase sequence | When |
|---|---|---|
| `lofi-hifi` | 0–3 → H1 → **3b** (L1, L2) → 4 → (4a optional) → 5 → 5b → 6 → 7 → 8 | Structure, flows or states uncertain; several roles; early stakeholder rounds |
| `hifi` | 0–2 → **3a** → H1 → 4 → **4a** (K1–K3) → H2 → 3 → H3 → 5 → 5b → 6 → 7 → 8 | Structure clear, time short; direction fixed on key screens first |
| `code` | 0–2 → **3a** → H1 → 4 → **4a** as HTML → H2 → 3 → H3 → (3b as HTML) → 5 → 5b → 6 in code → 7 → 8 | The result will be code anyway. Comments in the browser with **pinpoint** (same review chain as Figma). **Gap:** the Figma check scripts do not apply; code check tools (axe, tokens → CSS) are on the roadmap |

**Design system** – an existing one (which) or a custom one: provisionally in `dops-grill` block 5c, finally as a DDR after the coverage check in `dops-slices`; `STATUS.md` → `design_system`, consequences for phases 3b–7 in `knowledge/methods/design-system-choice.md`.

**Design profiles:** House rules have a core (always) and profiles (`business-app`, `expressive`, …) chosen per project in `STATUS.md` – `knowledge/house/README.md`.

**Rule budget:** New rules normally require evidence from ≥ 2 projects or a standard – otherwise `[Candidate]` (checked, but at most severity 2). `bin/rule-audit.py` measures the inventory, duplicates, load weight and which rules are cited in projects; `dops-retro` promotes or removes them.

**Time tracking:** `dops-start` records the session start in `zeit.log`, the skills add the phase and the designer's active minutes at the end; `bin/dops-time.py --apply` writes "Actual h" next to "Plan h" in `STATUS.md`. The retro weighs cost alongside quality.

**Feedback & retro:** `feedback/README.md` – notes via `bin/dops-feedback` or in Obsidian (`feedback/inbox.md`), processed in the system with **`dops-improve`** (double-click `start.command` in this repo; rules in `AGENTS.md`), retro at project end with `dops-retro`; every measure with an FB ID in the CHANGELOG, effectiveness checked in the next project. Retro numbers come from `bin/retro-data.py`: it merges Figma and pinpoint comments, stories, DDRs and times into a fixed set of metrics (right first time, rounds per thread, causes), so projects can be compared and measures checked. `dops-handoff` adds up to three observations per session, only if they are worth it.

**Refinement rules:** Reviewer and implementer are separate sessions (no self-assessment). Comment convention: `reviews/README.md`. Knowledge base: `knowledge/INDEX.md`. At most two rounds before the freeze, provided the exit criterion is met.

Status values in `STATUS.md`: `open` · `in progress` · `review` · `done`.

---

## Usage

```bash
# Create a new, self-contained project
./new-project.sh <project-slug> "<Project name>"
```

**Installation:** `git clone https://github.com/tom-binder/design-ops.git design-ops && cd design-ops`, then optionally `python3 bin/dops-config.py set language <tag>` (e.g. `en`, `de-AT`; default = OS language). `./install.sh` (global skill links) is only needed for projects created before 1.4.0; this repo links its maintenance skills (`dops-improve`, `dops-retro`) itself.

### Self-contained projects (since 1.4.0)

Every new project gets its own versioned copy of the system and runs without this repo – on another computer, for another person or in the cloud:

```
my-project/
├── .design-ops/       # skills, bin, knowledge, VERSION – do not edit
├── .claude/skills/    # relative links into .design-ops/skills (Claude Code)
├── .agents/skills/    # the same for Antigravity and other agents
├── AGENTS.md · STATUS.md · docs/ · reviews/ …
```

- **In parallel:** each project keeps its version; a change here does not affect running projects.
- **Update** (in the project, when you want it): `python3 .design-ops/bin/dops-vendor.py --update`, then commit. It fetches the source recorded at creation, or `--from <path|git-url>`. Files changed by hand stop the update. `--status` shows version and changes.
- **Not included:** MCP servers (Figma), sign-ins and tokens – everyone sets these up themselves; `.design-ops/bin/dops-doctor.py` shows what is missing.
- **Feedback** stays in the project (`feedback/`) until `dops-improve` takes it over here.
- **Global skills:** in Claude Code, skills in `~/.claude/skills` win over project skills of the same name. Once no older project needs them: `./install.sh --unlink`.
- **Retrofit an older project:** `python3 bin/dops-vendor.py <project>`, then set `$DOPS_HOME` = `.design-ops` in its `AGENTS.md` and `start.command`.
- **Systems:** macOS and Linux, any shell (bash, zsh, fish …) – only Python 3 and Git are required. On Windows use WSL; native Windows is not supported yet.

Then start the AI agent in the project folder. `AGENTS.md` loads process and status automatically.

**Start the agent:** double-click `start.command` in the project folder (macOS) or run `./start.command` there in any shell (macOS, Linux). `./start.command --tmux` opens one tmux session per project and returns to it next time – useful on a server, because the agent keeps running when the window closes. If `prompts/next.md` exists, it is passed as the first prompt and archived as `prompts/done/YYYYMMDD-HHMM_<title>.md`.
**Prompt convention:** The first line of a prompt is its title (e.g. "Refinement R1 – implementation, part 2: triage and fixes") – the archive name is derived from it. `dops-handoff` automatically saves the next session's start prompt as `prompts/next.md`.

**Session entry (every new session):**
> Read `STATUS.md` and the latest handoff referenced there. Continue with the next phase named there.

---

## AI tools (tool-neutral, since 0.8.0)

design-ops is not tied to a specific AI tool: process, knowledge and templates are Markdown, check scripts run in the terminal, Figma scripts via the Figma MCP server. Skills and rules name **capabilities**; the mapping per tool lives only here (FB-011).

| Capability | Claude Code | Antigravity | Other tool |
|---|---|---|---|
| Loader (rules) | `CLAUDE.md` → imports `AGENTS.md` | reads `AGENTS.md` directly | `AGENTS.md` (standard for many agents) or a file pointing to it |
| Skills | `.claude/skills/` (project) or `~/.claude/skills/` (global) | `.agents/skills/` (project) or `~/.gemini/config/skills/` (global) | folder with `SKILL.md`; path via `DOPS_SKILL_DIRS` to `install.sh` |
| Invoke a skill | `/dops-…` | name the skill in the prompt (selected via its description) | name the skill |
| Start with prompt | `start.command`, prompt is passed | `DOPS_AGENT=agy` (CLI) or `app:Antigravity` (IDE) – prompt on the clipboard | `DOPS_AGENT=<command>` or `app:<App>` |
| Questionnaire tool (principle 12) | `AskUserQuestion` | if unavailable: numbered list with a recommendation per item | same |
| Web search, page fetch | WebSearch, WebFetch | the agent's built-in search | built-in search |
| Browser (screenshots) | Claude in Chrome, built-in browser, Playwright | Antigravity browser agent | Playwright or similar |
| Read/write Figma | Figma MCP (`use_figma`) + Figma plugin skills | set up the Figma MCP server (`use_figma`) | Figma MCP server |
| Comments on coded designs | **pinpoint** (`npm install -g github:tom-binder/pinpoint`, checked by `dops-doctor.py --only pinpoint`) – proxy/static server with browser overlay, CLI for agents | same | same (Node ≥ 18) |
| Comments arrive live in the session | **channels** (research preview): `bin/figma-channel.py` for Figma, `pinpoint channel` for coded designs – see below | – (polling with `figma-comments.py` / `pinpoint list`) | – |

**Set up prerequisites:** `bin/dops-doctor.py` checks per tool Python, Git, the dops skills, the Figma MCP server, Figma skills and the Figma token, and sets up what is missing – own skills without asking, MCP servers/plugins after "y" (Claude Code: `claude mcp add`/`claude plugin install`; Antigravity: `agy mcp add` or an entry in `~/.gemini/config/mcp_config.json` with backup), tokens never automatically. `start.command` runs it at start (once per 24 h); agents ask in the chat and then call `--fix --only <id> --yes`.
**Choose the tool:** `DOPS_AGENT` (environment) or permanently `python3 bin/dops-config.py set agent agy`; default `claude`.

**Figma comments live (Claude Code channel).** `bin/figma-channel.py` watches the comments of one Figma file and pushes them into a running Claude Code session – no `/loop` polling in the session. A **round** goes out once the designer has been quiet for 5 minutes (`--settle`), or at once when a comment or reply says **"claude los"** / "claude go" (`--trigger`). A designer's **reply in a thread** arrives within seconds, so the thread works like a chat. Feedback in Figma: **👀** reaction = picked up, **✅** = implemented, **❓** = question in the thread; the agent's replies start with **🤖** (the channel ignores those, so it never answers itself). Only comments of `--authors` reach the session: anyone allowed to comment on the file could otherwise steer the agent. Use Figma user ids, not display names (anyone can copy a name); the default `me` (the token's owner) needs the token scope `current_user:read`, otherwise the channel lets nothing through and says why. A lone "claude los" with nothing new still gets an answer. Token: `FIGMA_PAT` or the file `~/.config/design-ops/figma-pat` (chmod 600). Setup in the project:

```json
{ "mcpServers": { "figma": { "command": "python3", "args": ["<DOPS_HOME>/bin/figma-channel.py", "--file-key", "<KEY>", "--authors", "<FIGMA_USER_ID>"] } } }
```

then `claude --dangerously-load-development-channels server:figma` (custom channels run only as development channels in an interactive session; Claude Code asks for confirmation at every start; add `--remote-control "<project>"` to drive it from phone or browser). Same pattern for coded designs: `pinpoint channel`.

**Long-running session (server, Remote Control).** When the session keeps running – say on a server with a channel, steered via Remote Control – it is not ended between phases: every restart there needs a confirmation on the server. Instead type `/clear` in the app, then "next phase" – the agent runs `bin/dops-start --in-session`, which archives `prompts/next.md` and logs the start in `zeit.log` like `start.command`, and works through the prompt. The environment variable `DOPS_LIVE=1` (in the session's start script) tells `dops-handoff` to recommend this instead of "end the session".

## Language (since 1.0.0)

| What | Language | Setting |
|---|---|---|
| Skills, `AGENTS.md`, knowledge base, code comments | English | fixed |
| Chat | `chat_language` | `python3 bin/dops-config.py set chat_language de` |
| Project documents, Figma comments and labels, script output (German/English, otherwise English) | `docs_language` | `python3 bin/dops-config.py set language de-AT`; per project `STATUS.md` → `language` |
| Product UI copy | UI language from the PRD | `dops-grill` |

Without a setting, the OS language (macOS) applies. `python3 bin/dops-config.py show` prints the resolved values including date and number format and `dops_home`. New projects start with English templates; `dops-grill` translates them once into `docs_language` and leaves the identifiers unchanged. Other install locations: `dops-config.py set dops_home <path>`; projects with their own copy always use that copy.

**Note:** Rules and rubrics have been tested with Claude. A project stays with one tool; the retro compares quality and time per tool. The check scripts measure independently of the model.

---

## Structure

```
design-ops/
├── README.md            # this document (English)
├── CHANGELOG.md
├── install.sh           # global skill symlinks (maintenance, older projects) + git init; --unlink removes them
├── new-project.sh       # create a self-contained project from templates/project
├── templates/project/   # project skeleton
├── skills/              # own skills (prefix dops-)
├── knowledge/           # knowledge base (English): rubrics, house core, design profiles, standards (index: knowledge/INDEX.md, identifiers: knowledge/identifiers.md)
├── README.de.md         # German edition of this document
├── AGENTS.md            # loader for maintenance sessions (rules for system changes), tool- and language-neutral (English)
├── CLAUDE.md            # imports AGENTS.md (Claude Code)
├── start.command        # double-click: AI agent in the system repo (prompt from prompts/next.md)
├── feedback/            # feedback inbox, FB files, retros (README there)
├── publish/             # rules for the public edition (private repo only)
└── bin/                 # tools: dops-start, dops-feedback, dops-time.py, figma-comments.py, figma-channel.py, check-md.py, ddr-index.py,
                         #   rule-audit.py, retro-data.py, state-matrix.py, figma-visual-audit.js, figma-structure-audit.js,
                         #   figma-check-prototype.js, figma-state-coverage.js, figma-wireframe-kit.js, figma-moodboard.js,
                         #   figma-save-version.js (deprecated), refs-check.py, dops-doctor.py, dops-config.py, dops_i18n.py, dops-export-public.py,
                         #   dops-vendor.py (system copy in projects: install, update, status), dops-new.py (logic of new-project.sh)
```

## External skills (load when needed)

- Figma: set up the Figma MCP server in the respective tool (see "AI tools"); in Claude Code additionally the plugin `claude plugin install figma@claude-plugins-official` (skills figma-use, figma-generate-design, figma-generate-library, figma-code-connect). Writing requires a Full Seat.
- Matt Pocock (reference/inspiration): `npx skills@latest add mattpocock/skills` – only individual skills when needed; `dops-*` are design-specific forks.

## System roadmap

- [x] v0.2: refinement phase, `dops-critique`, `dops-review`, knowledge base, comment tool
- [ ] v0.2.x: `dops-present` (presentation from repo artefacts, source per slide), feedback inbox `feedback/`
- [x] v0.6: fidelity path (low-fi → hi-fi · hi-fi · code) and design system at project start, phase 3b low-fi, rule budget, time tracking
- [ ] v0.3: `dops-design-md`, token sync DESIGN.md → Figma variables, fill `standards/` + `platforms/`, code-first check tools (axe, tokens → CSS) – prerequisite for a full `code` fidelity path
- [ ] v0.3: token sync DESIGN.md → Figma variables
- [ ] v0.4: packaging as a plugin (open agent plugin specification: skills + MCP), cross-tool
- [ ] Retrospective after every project → CHANGELOG
