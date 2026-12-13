# design-ops – system loader (maintenance and development)

Applies to every AI tool (Claude Code imports this file via `CLAUDE.md`; Antigravity and others read it directly). This repo is the **system**, not a project. Sessions here improve process, skills, knowledge, templates and tools.

`$DOPS_HOME` = this repository's root (`python3 bin/dops-config.py get dops_home`).

## Required reading at session start
1. `README.md` (phase model, principles, version) – English; `README.de.md` is the German edition
2. `CHANGELOG.md` (top two entries)
3. `feedback/README.md` and `feedback/inbox.md`; open `feedback/FB-*.md` (status ≠ effective)
4. `knowledge/identifiers.md` (language rules, canonical identifiers)

## Standard workflow
Process feedback or a request → skill **`dops-improve`**. Project retrospective → skill **`dops-retro`**.

## Language (FB-013)
- Resolve with `python3 bin/dops-config.py show`: chat in `chat_language`; FB files in the language of whoever gives the feedback.
- **AI-facing system files are English:** skills, `AGENTS.md`, `knowledge/`, code comments, agent instructions in scripts. `CHANGELOG.md` is English from 1.0.0.
- **Human-facing text follows the user's language:** `README.md` (English) and `README.de.md` (German) are kept in sync; script console output and generated documents use `bin/dops_i18n.py` (English + German, fallback English).
- Machine identifiers are English and never translated; German aliases stay readable (`knowledge/identifiers.md`). A new identifier → add it there and accept its alias in the reading script.

## Rules
- **Every change has an occasion** (FB-ID) and is recorded in `CHANGELOG.md`; bump the version in `VERSION`, `README.md` and `README.de.md` (patch: fix/addition · minor: new phase, skill, tool, rubric · major: incompatible structure).
- **IDs are stable** (P, X, KA, V, Z, PR, H, B, K …): never renumber, only add.
- **Rule budget:** a new rule (P, X, KA, V, Z, PR, F …) is regular only with evidence from ≥ 2 projects or a norm/guideline, otherwise `[Candidate]` with source; after knowledge changes run `python3 bin/rule-audit.py` (no duplicates, no load-weight warning).
- **Core before profile:** project-independent rules in `knowledge/house/`, style/domain-dependent ones in `knowledge/profiles/`.
- **Measure, don't admonish:** prefer a check script over a text rule.
- **Projects are self-contained** (FB-017): `new-project.sh` puts a versioned copy (`skills`, `bin`, `knowledge`) into `<project>/.design-ops` via `bin/dops-vendor.py`. So skills reach other files only via `$DOPS_HOME/…`, scripts find theirs relative to `__file__`, and nothing writes into `$DOPS_HOME` from a project. Maintenance-only files → `EXCLUDE` in `dops-vendor.py`. Changes here reach a project only through its update.
- **Any shell** (FB-018): scripts that projects or users run are Python 3 (standard library) or plain `sh`, no zsh/bash features, no macOS-only command without a fallback; install hints per system via `pkg()` in `dops-doctor.py`.
- **Templates do not change existing projects** – name affected projects in the CHANGELOG and offer a retrofit.
- Before every commit: `python3 bin/check-md.py --fix .` must report OK; check scripts syntactically.
- New/renamed skills → `./install.sh` (links into the tools' skill folders, README → "AI tools").
- **Keep prerequisites measurable:** a new skill needing an MCP server, plugin or token → entry in `bin/dops-doctor.py` (`NEEDS`, possibly `ITEMS`).
- **Prerequisites** (skills, MCP servers, plugins): `python3 "$DOPS_HOME/bin/dops-doctor.py" [--skill <name>]`. If something is missing: set up own skills without asking (`--fix --only dops-skills`); MCP servers and plugins **only after the user agrees** (questionnaire), then `--fix --only <id> --yes`; never create tokens/secrets – show the command for the user to run. `start.command` checks this at start (once per 24 h).
- **Optional tools stay optional:** a skill must work without an optional tool (`dops-doctor.py` item with `pflicht=False`, e.g. `pinpoint`) – it names a fallback; agents fetch the tool only on need and after informing and asking the user (template `AGENTS.md` → Optional tools).
- **Write tool-neutral:** skills and rules name capabilities (questionnaire tool, web search, browser, Figma MCP), not tool names; the mapping per tool lives only in README → "AI tools".
- **Decisions as a questionnaire** (README principle 12): two or more open decisions → questionnaire tool, recommendation first; never decide unanswered points yourself.
- **Release** (after the version commit): `git push` (private repo); then the public edition: `python3 bin/dops-export-public.py <public-clone> --owner <github-user> --commit --push` – the denylist (`publish/denylist.txt`) must be clean; a new private name (project, client, person) → add it to `publish/replace.tsv` and `publish/denylist.txt` first. Never push the private repo's history publicly.
- Paths in AI-facing text: `$DOPS_HOME/…`, never a user-specific absolute path.
