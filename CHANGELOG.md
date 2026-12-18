# Changelog – design-ops

Public edition; FB-IDs refer to the maintainer's feedback log.

## 1.7.2 – 18.12.2026
Basis: **FB-022** (18.12.2026).
- **Options are no notes** (FB-022.1): `bin/dops-feedback` answers `--help` with the usage and rejects unknown options instead of writing them to the inbox. Taken over from an uncommitted change on the server.

## 1.7.1 – 18.12.2026
Basis: **FB-021.1** (found when updating the first project).
- **Fix: rounds were undercounted for pinpoint comments.** `bin/retro-data.py` recognised a delivery only by words such as "Umgesetzt"; it now uses the author and status pinpoint stores. Figma comments still need a marked reply.

## 1.7.0 – 18.12.2026
Basis: **FB-021** (18.12.2026).
- **Repeatable retro numbers** (FB-021.1): new `bin/retro-data.py` merges Figma and pinpoint comments, stories, DDRs and `zeit.log` into a fixed set of metrics (right first time, rounds per thread, causes A–G, repeat offenders, hot spots). Causes are assigned once in `reviews/retro-causes.tsv` and reused, so a second run gives the same numbers; `--compare` puts an earlier retro next to it. `dops-retro` steps 2–6 use it instead of counting by hand.
- **Observations from the sessions** (FB-021.1): `dops-handoff` appends at most three lines to `reviews/retro-notes.md`, only if the chat shows something worth keeping; raw chat logs are not searched.
- Checked against RETRO-001: same 111 designer and 16 AI threads, 29 DDRs.

## 1.6.1 – 18.12.2026
Basis: feedback inbox 18.12.2026 (assessment on publishing design-ops).
- **Internal notes stay private:** new folder `docs/internal/` for notes with project, client or person names; `bin/dops-export-public.py` excludes it from the public edition, so the denylist check no longer stops the export. First note: `docs/internal/veroeffentlichung-einschaetzung.md`; `publish/README.md` lists the folder.

## 1.6.0 – 16.12.2026
Basis: **FB-020** (15.–16.12.2026).
- **Figma comments live in the session** (FB-020.1) (`bin/figma-channel.py`, Claude Code channel, research preview): pushes a round after 5 minutes of quiet or at once on "claude los", designer replies within seconds; feedback in Figma with 👀 / ✅ / ❓ reactions and 🤖 replies; tools `figma_list`, `figma_reply`. Replaces the `/loop` polling of `figma-comments.py` where a live session runs. Token also from `~/.config/design-ops/figma-pat`. Only comments of `--authors` (Figma user ids; default: the token's owner) reach the session – fail closed if unknown (FB-020.2). A lone "claude los" with nothing new still gets an answer.
- **Next phase without a restart** (FB-020.3): `bin/dops-start --in-session` archives `prompts/next.md`, logs the start and prints the prompt, for sessions that keep running (server, Remote Control). The designer types `/clear`, then "next phase" / „nächste Phase“; project `AGENTS.md` maps the phrase to the command. `dops-handoff` recommends this instead of ending the session when env `DOPS_LIVE` is set. New identifier in `knowledge/identifiers.md`.

## 1.5.1 – 13.12.2026
Basis: **FB-019** (13.12.2026).
- **Existing material first** (FB-019.1): `dops-grill` starts by asking what already exists and where (designs, design system, product documents, predecessor) and whether existing designs are a binding basis, a starting point or only a reference. Skips what the briefing already answers; links go into the brief and `STATUS.md`.

## 1.5.0 – 13.12.2026
Basis: **FB-018** (13.12.2026).
- **Start from any shell** (FB-018.1): `bin/dops-start` rewritten in Python, `start.command` is plain `sh` – bash, zsh, fish, dash …, macOS and Linux, zsh no longer needed. Same behaviour as before; also finds the agent with a short PATH, never overwrites an archived prompt, passes very long prompts as a file reference, and names the file if there is no clipboard.
- **One tmux session per project** (FB-018.2): `./start.command --tmux` opens it or returns to it; without tmux it starts normally.
- **Project creation** (FB-018.3): `new-project.sh` calls the new `bin/dops-new.py` (no bash/perl needed) and says so if the first commit fails because the Git identity is missing.
- **Hints per system** (FB-018.4): `dops-doctor.py` shows install commands for macOS, apt, dnf, pacman, zypper, apk; PyYAML comes from the system package where pip is blocked (PEP 668); Figma token on Linux via `FIGMA_PAT`.
- `dops-vendor.py` renews the generated `start.command` of 1.4.x on update; files changed by hand stay untouched.
- Windows: via WSL; native support is open (FB-018.5).

## 1.4.1 – 13.12.2026
Basis: **FB-017.5, FB-017.6** (13.12.2026).
- **Maintenance skills in the repo** (FB-017.5): `dops-improve` and `dops-retro` are linked in this repo's `.claude/skills` and `.agents/skills`; `dops-doctor.py` checks these in a maintenance session and no longer recreates the global links there. The public export keeps the links.
- **PyYAML is checked** (FB-017.6): new optional item `pyyaml` in `dops-doctor.py` (installs after asking) – needed by `ddr-index.py` and the frontmatter check of `check-md.py`.

## 1.4.0 – 13.12.2026
Basis: **FB-017** (13.12.2026).
- **Self-contained projects** (FB-017.1): `new-project.sh` puts a versioned copy of the system (`skills`, `bin`, `knowledge`, README) into `<project>/.design-ops`, with relative links in `.claude/skills` and `.agents/skills`. No absolute paths any more; projects run without the design-ops repo, in parallel on different versions, for other people and in the cloud. New `bin/dops-vendor.py`.
- **Update on request** (FB-017.2): `dops-vendor.py --update [--from <path|git-url>]` in the project; stops on files changed by hand (`--force` overwrites), `--status` shows version and changes. Nothing is committed automatically.
- **Feedback from projects** (FB-017.3): in a project copy, `dops-feedback` and `dops-retro` write into the project's `feedback/`; `dops-improve` takes it over. `dops-improve` and the release tools are not copied. `dops-feedback` is now Python (runs without zsh).
- **The copy wins** (FB-017.4): `dops-config.py` ignores a global `dops_home` inside a project copy; `dops-doctor.py` checks the project's skill links, uses one 24-h stamp per project and reports global dops skills that hide the project's version; `install.sh --unlink` removes the global links. `check-md.py` skips `.design-ops`.

## 1.3.1 – 11.12.2026
Basis: **FB-016.4, FB-016.5** (11.12.2026).
- **Optional tools stay optional** (FB-016.4): new rule in `AGENTS.md` and in the project template `AGENTS.md` – fetch an optional tool (e.g. pinpoint) only when a step needs it, tell the designer in one sentence what it does and costs, ask, install only after yes; otherwise use the fallback and never block the phase. Fallback sentences in `dops-review`, `dops-critique`, `dops-keyscreens`, `dops-wireframe`.
- **pinpoint is public** (FB-016.5): `npm install -g github:tom-binder/pinpoint` (0.3.0, MIT). `dops-doctor.py` default source, README "AI tools" and the public-export replacement updated.
- **README with pictures** (FB-016.5): "At a glance" section in `README.md` and `README.de.md` with a phase-model diagram, real `dops-doctor` output and pinpoint on a coded design; images in `docs/images/`, regenerated by `bin/readme-images.sh` (source `docs/images/src/phases.html`).
- `dops-doctor.py`: English output uses English quotation marks.

## 1.3.0 – 11.12.2026
Basis: **FB-016** (11.12.2026; origin: the review overlay built in project C).
- **pinpoint – comments on coded designs** (FB-016.1): new standalone tool in its own repo (`pinpoint` 0.2.0, private). A local proxy in front of any dev server (`pinpoint serve --target <port>`) or a static folder (`--dir`) injects a framework-free browser overlay (Web Component, Shadow DOM): pins on elements, panel with threads, status, jump to page/element. Stores `reviews/pinpoint.json` + Markdown log; CLI for agents (`list`, `add`, `reply`, `status`); optional Vite plugin. Agents cannot set `resolved`.
- **One comment schema `pinpoint/1`** (FB-016.2): types `design · content · logic · decision · question · bug · a11y · idea · manual`, each with aliases (`D:` … `M:`, words, German words, `[AI-…]`/`[KI-…]`, `[D]`); status `open · question · in_progress · implemented · resolved`. Spec in the pinpoint repo. `figma-comments.py` reads all aliases (new types B, A, I); `knowledge/identifiers.md` and template `reviews/README.md` updated.
- **design-ops knows the tool** (FB-016.3): `dops-doctor.py` item `pinpoint` (optional; install `npm install -g <source>`, source `DOPS_PINPOINT_SRC`, else local clone, else the GitHub repo) for `dops-review`, `dops-critique`, `dops-keyscreens`, `dops-wireframe`; these skills describe the code path (collect, post findings, reply, never resolve). README "AI tools" and fidelity path `code` updated; template `AGENTS.md` names the tool.
- `publish/`: replacements and denylist entries for the new names.

## 1.2.0 – 11.12.2026
Basis: **FB-014** (11.12.2026; evidence project B: phase 4 2.25 h vs. refinement 8.75 h, S01 8 rounds to the freeze, 12 of 15 DDRs after phase 4 were basic layout/style decisions) and **FB-015** (inbox 10.12.2026, project B R10).
- **Direction before volume** (FB-014.1): new sequence for `hifi`/`code` – 0–2 → **3a flow skeleton** (IA in a few lines, core flows as a list, choice of key screens) → H1 → 4 moodboard → **4a key screens** → H2 → 3 full flows and slices → H3 → 5 … `lofi-hifi` unchanged, 4a optional. README principles 4 and 6 refined; `dops-grill` no longer leads straight into full slices on `hifi`/`code`; `dops-slices` has mode 3a.
- **New skill `dops-keyscreens`** (phase 4a, FB-014.2): 2–3 hi-fi key screens with real content covering the visual vocabulary; rounds K1–K3 via Figma comments, critique optional; at the direction approval one reconciliation: `DESIGN.md` final (1.0.0), direction DDR, `refs.md` verdicts, PNG exports in `docs/key-screens/`, harvest list for the component API. New method `knowledge/methods/key-screens.md` (coverage list of 10 vocabulary elements). `dops-doctor.py`: needs Figma MCP, token, skills.
- **Where the moodboard lives** (FB-014.3): `STATUS.md` → `moodboard: both · tool · vault` (default `both`: Figma or another named design tool leads, the vault keeps only the minimum needed to continue without the file – `refs.md` with local screenshots, source, reason, verdict; `DESIGN.md`; DDRs; exports). `dops-moodboard` asks at the start and reconciles tool comments once at the approval; on `hifi`/`code` its tokens are a draft (0.x) until 4a.
- **Templates** (FB-014.4): STATUS phase rows 3a and 4a and key `moodboard`; `03-flows.md` section `## Key screens`; `docs/key-screens/README.md`; moodboard README and DESIGN.md note; template `AGENTS.md` skill list. New identifiers in `knowledge/identifiers.md` (page `Key Screens`, section `## Key screens`, `docs/key-screens/`, `moodboard`, phases `3a`/`4a`, rounds `K<n>`).
- **Named Figma versions** (FB-015.1): skills (`dops-review`, `dops-wireframe`, `dops-moodboard`, `dops-keyscreens`, `dops-handoff`), template `AGENTS.md` and README principle 13 use the Figma MCP tool `save_file_version`; `figma.saveVersionHistoryAsync` is a no-op inside `use_figma`. `bin/figma-save-version.js` is deprecated and now throws with a hint instead of reporting a false `ok`.

## 1.1.0 – 10.12.2026
Basis: **FB-010.3** (remote backup).
- **Private remote + public edition:** the system lives in a private GitHub repo with full history. New `bin/dops-export-public.py` builds a cleaned public edition with its own history: no FB/RETRO files, no done prompts, CHANGELOG from 1.0.0, project names neutralised (`publish/replace.tsv`), MIT `LICENSE`; a denylist (`publish/denylist.txt`) blocks the commit on any hit. `publish/` is never exported. Release rule in `AGENTS.md`.
- **Project remotes:** `dops-grill` asks once for a private GitHub repo (`gh repo create … --private --push`); template `AGENTS.md`: push after each phase commit if a remote exists. `dops-doctor.py`: optional item `github` (gh installed and signed in), needed by `dops-grill`.
- Remaining German help text in `dops-doctor.py` translated; personal name replaced by roles in `feedback/README.de.md`, `knowledge/identifiers.md`, `README.de.md`.

## 1.0.0 – 10.12.2026
Basis: **FB-013** (10.12.2026). From this version the CHANGELOG is written in English.
- **Language-neutral system.** AI-facing text is English: all 10 skills, the knowledge base (21 files, rule IDs and order unchanged: 151 rules, 26 candidates), both `AGENTS.md`, project templates and code comments. Human-facing output follows the user's language: chat (`chat_language`), project documents, Figma comments/labels, script output and generated documents (`docs_language`), with date/number format per language (FB-013.2/.3).
- **Language settings** (FB-013.1): new `bin/dops-config.py` (`show`/`get`/`set`/`unset`; keys `language`, `chat_language`, `dops_home`, `agent`). Order: project `STATUS.md` → `language` > `~/.config/design-ops/config` > OS language. Script messages via new `bin/dops_i18n.py` (English, German; fallback English).
- **Identifiers** (FB-013.4, **breaking for new projects**): canonical English identifiers in new `knowledge/identifiers.md` – Figma pages `Presentation`, `Wireframe Kit`; variant property `State`; story section `Screens & States` (`States`, `Excluded`); refs column `Image`; STATUS `Actual h`, `build_stage`, `language`; markers `[ASSUMPTION]`, `[Candidate]`; AI comment prefix `[AI-…]`; DDR keys `area`, `affects`, `summary`, `supplements`, `supersedes`, markers `ddr-header`; review files `R<n>-findings.md`, `R<n>-comments.*`. All reading scripts accept the German names, so existing projects keep working. Wireframe kit creates English names and reuses an existing German kit.
- **For other people** (FB-013.5): `README.md` in English, `README.de.md` German; `feedback/README` in both; path `~/Projekte/design-ops` replaced by `$DOPS_HOME` (resolved by `dops-config.py`, written into new projects by `new-project.sh`); `start.command`, `install.sh`, `dops-start`, `dops-feedback` messages bilingual.
- `rule-audit.py`: load-weight limit 8000 → 9000 words, because the same content takes about 13 % more words in English (business-app set 7346 → 8287 words); `--project` added as an alias of `--projekt`.
- `dops-grill` translates the English project skeleton into `docs_language` once, keeping identifiers.
