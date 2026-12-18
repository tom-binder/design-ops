# Identifiers and language rules (since 1.0.0)

> Source of truth for language-neutral operation (FB-013). AI-facing text is English; human-facing output follows the user's language. Machine identifiers are English and fixed; scripts also accept the German aliases so projects created before 1.0.0 keep working.

## Which language where

| Text | Language |
|---|---|
| Skills, `AGENTS.md`, `knowledge/`, code comments, agent instructions inside scripts | English |
| Chat with the user | `chat_language` |
| Project documents (brief, CONTEXT, PRD, flows, stories, DDRs, DESIGN.md, content, reviews, STATUS, handoffs), Figma comments, Figma labels and annotations, presentation | `docs_language` |
| Product UI copy in designs | UI language from the PRD |
| Date and number formats in human-facing text | from `docs_language` (`dops-config.py show` prints them) |
| Machine identifiers (table below), rule IDs, file names, frontmatter keys | English, never translated |

Resolve languages at session start: `python3 "$DOPS_HOME/bin/dops-config.py" show` (order: project `STATUS.md` → `language` > `~/.config/design-ops/config` > operating-system language). `$DOPS_HOME` = root of design-ops (`dops-config.py show` prints it; default `~/Projekte/design-ops`).

When a project template is filled for the first time, translate its headings and guidance into `docs_language`, but keep every identifier from the table below unchanged.

## Machine identifiers

| Canonical (English) | German alias (accepted) | Used by |
|---|---|---|
| Figma page `Components` | – | structure audit |
| Figma page `Screens` | – | structure audit, state coverage |
| Figma page `Presentation` | `Präsentation` | structure audit, prototype check |
| Figma page `Wireframe Kit` | `Wireframe-Kit` | wireframe kit, structure audit |
| Figma page `Flows`, `Moodboard` | – | – |
| Figma page `Key Screens` | `Leitscreens` | `dops-keyscreens` |
| Flows section `## Key screens` (columns `Key screen` · `Flow` · `Covers (#)`) | `## Leitscreens` | `dops-slices` 3a, `dops-keyscreens` |
| Folder `docs/key-screens/` (PNG exports `<SC-id>-<slug>.png`) | – | `dops-keyscreens` |
| STATUS frontmatter `moodboard`: `both` · `tool` · `vault` | – (values `beides` · `tool` · `vault` read as aliases) | `dops-moodboard` |
| Phase IDs `3a` (flow skeleton), `4a` (key screens) | – | `dops-time.py`, STATUS |
| Variant property `State` | `Zustand` | state coverage, wireframe kit |
| Story section `## Screens & States` | `## Screens & Zustände` | `state-matrix.py` |
| Story table columns `Screen` · `States` · `Excluded` | `Zustände` · `Ausgeschlossen` | `state-matrix.py` |
| Reference table column `Image` (with `ID`) | `Bild` | `refs-check.py` |
| STATUS phase table columns `Plan h` · `Actual h (clock/active)` | `Ist h (Uhr/aktiv)` | `dops-time.py` |
| STATUS frontmatter `build_stage` | `ausbaustufe` | skills, critique |
| STATUS frontmatter `language` | – | `dops-config.py` |
| Marker `[ASSUMPTION]` | `[ANNAHME]` | all |
| Marker `[TBD]` | – | all |
| Marker `[Candidate]` (rule not yet proven) | `[Kandidat]` | `rule-audit.py` |
| AI comment prefix `[AI-D]`, `[AI-L!]` … | `[KI-D]`, `[KI-L!]` … | `figma-comments.py` |
| Comment types per schema `pinpoint/1` (pinpoint repo `schema/SCHEMA.md`): `design` `content` `logic` `decision` `question` `bug` `a11y` `idea` `manual`; prefixes `D:` `C:` `L:` `E:` `?:` `B:` `A:` `I:` `M:` or the word, `!` = blocker | `[D]` …, German words `inhalt` `logik` `entscheidung` `frage` `fehler` `idee` `manuell` | `figma-comments.py`, `pinpoint` |
| Comment status (pinpoint): `open` · `question` · `in_progress` · `implemented` · `resolved` (human only) | `offen` · `rückfrage` · `umgesetzt` · `erledigt` | `pinpoint` |
| Code comment store `reviews/pinpoint.json` (+ `.md`) | – | `pinpoint`, review, critique |
| Retro files `reviews/retro-causes.tsv` (codes `A`–`G`, pattern), `reviews/retro-notes.md` (`correction` · `detour` · `worked`), `reviews/retro-data.md`; block `<!-- retro-data:start v1 -->` with fixed metric keys (`first_pass_pct`, `cause_A_pct` …) | – | `retro-data.py`, `dops-retro`, `dops-handoff` |
| Wireframe-kit text styles `Title` · `Heading` · `Body` · `Small` · `Label` | `Titel` · `Überschrift` · `Text` · `Klein` | wireframe kit, moodboard |
| Severity `0–4` | Schweregrad / Grad | all |
| Review files `reviews/R<n>-findings.md`, `R<n>-comments.md/.json`, `L<n>-findings.md`, `R<n>.md`, key-screen rounds `K<n>.md`, `K<n>-comments.md` | `R<n>-befunde.md`, `R<n>-kommentare.md/.json` | critique, review, retro |
| DDR frontmatter `area` · `affects` · `summary` · `supplements` · `supersedes` · `source`; markers `<!-- ddr-header:start/end -->` | `bereich` · `betrifft` · `kurz` · `ergaenzt` · `ersetzt` · `quelle`; `ddr-kopf` | `ddr-index.py` |
| Env `DOPS_LIVE` (session keeps running, e.g. on a server with a comment channel); phrase "next phase" → `dops-start --in-session` | „nächste Phase“ | `dops-handoff` 8, project `AGENTS.md`, `bin/dops-start` |

Not identifiers (free text in the document's language): STATUS phase status values, FB lifecycle states (`open` → `measure implemented (<version>)` → `effective` | `needs tightening`; German: `offen` → `Maßnahme umgesetzt (<Version>)` → `wirksam` | `nachschärfen`), triage modes in review logs.

Comment prefix codes: **D** design · **C** content · **L** logic · **E** decision (*Entscheidung*) · **?** question · **B** bug · **A** accessibility · **I** idea · **M** manually changed. The letters stay the same in every language; the human-facing guide (`reviews/README.md`) explains them in `docs_language`.

## Terms (German → English, for translation)

Befund → finding · Runde → round · Schweregrad/Grad → severity · Triage → triage · Freeze → design freeze · Ausbaustufe → build stage · Arbeitsweg → fidelity path · Gestaltungsprofil → design profile · Haus-Regeln/Kern → house rules/core · Prüfskript → check script · Regelbudget → rule budget · Kandidat → candidate · Handoff → handoff · Kommentar-Konvention → comment convention · Folie → slide · Zustandsabdeckung → state coverage · Komponenten-API → component API · Leitscreen → key screen · Designrichtung → design direction · Richtungs-Freigabe → direction approval · Flow-Gerüst → flow skeleton · the owner's first name → the designer.
