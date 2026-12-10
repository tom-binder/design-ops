# Changelog – design-ops

Public edition; FB-IDs refer to the maintainer's feedback log.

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
