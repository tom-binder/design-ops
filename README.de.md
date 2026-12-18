# design-ops

KI-gestütztes System zur Entwicklung digitaler Produkt-Designs.
Phasenmodell nach dem Muster von Matt Pocock: Interview → Spezifikation → vertikale Slices → frische Ausführungs-Sessions → Handoff-Dokumente.

**Version:** 1.7.1 · **Stand:** 18.12.2026 · **Owner:** Tom Binder · **Sprache:** Deutsch (englische Fassung: `README.md`)

![Phasenmodell: Discover, Direction, Build, Refine, Present – mit Handoffs zwischen den Sessions und drei Fidelity-Pfaden](docs/images/phases.png)

## Auf einen Blick

design-ops macht aus einem KI-Coding-Agenten (Claude Code, Antigravity …) einen Design-Partner, der in Phasen arbeitet: Er befragt dich, bis das Briefing trägt, schreibt das PRD, legt die visuelle Richtung auf wenigen Leitscreens fest, baut Screens in Figma oder Code, kritisiert sie gegen Regeln und deine eigene Dokumentation und bereitet die Präsentation vor. Jede Phase hinterlässt ein Dokument im Projekt-Repo – jede frische Session kann dort weitermachen, wo die letzte aufgehört hat.

- **Skills für jede Phase** – `dops-grill`, `dops-slices`, `dops-moodboard`, `dops-keyscreens`, `dops-wireframe`, `dops-critique`, `dops-review`, `dops-handoff` …
- **Eine Wissensbasis mit Rubriken** – Hausregeln, Profile, Heuristiken; jede Regel hat eine Quelle und ein Budget.
- **Prüfskripte statt Versprechen** – Markdown, Figma-Struktur, Zustände, Prototyp, Referenzen.
- **Ein System, das lernt** – Feedback bekommt eine ID, eine Maßnahme, eine Version und wird im nächsten Projekt wieder geprüft.

**Voraussetzungen werden gemessen, optionale Werkzeuge bleiben optional.** `dops-doctor` prüft, was ein Skill braucht, und richtet nur ein, was du freigibst:

![dops-doctor prüft die Voraussetzungen für den Skill dops-review](docs/images/doctor.png)

**Kommentare dort, wo das Design lebt.** Figma-Kommentare für Figma-Designs; für Designs in Code setzt das optionale [pinpoint](https://github.com/tom-binder/pinpoint) Pins direkt im Browser – mit denselben Präfixen, Status und derselben Review-Kette. Ohne pinpoint laufen Kommentare über den Chat.

![pinpoint auf einem Code-Design: Pins auf Elementen, ein Thread mit der Antwort des Agenten als umgesetzt markiert](docs/images/review-code.png)

---

## Prinzipien

1. **Artefakt pro Phase.** Jede Phase endet mit einem Dokument, das den Stand so beschreibt, dass eine frische KI-Session ohne Vorwissen weiterarbeiten kann.
2. **Repo ist die Quelle.** Chat-Verläufe sind flüchtig. Was nicht im Repo steht, existiert nicht.
3. **Referenzieren statt duplizieren.** Handoffs verweisen auf PRD, CONTEXT, DDRs per Pfad – sie kopieren keine Inhalte.
4. **Eine Denkphase, ein Kontextfenster.** Discovery und erste Struktur laufen in einer ununterbrochenen Session: Phase 1–3 (`lofi-hifi`) bzw. 1–3a (`hifi`/`code`); danach Handoff #1. Bei `hifi`/`code` bekommen Moodboard und Leitscreens eine eigene Session bis zur Richtungs-Freigabe (Handoff #2), danach vollständige Flows und Slices.
5. **Eine Session pro Slice.** In der Ausführung (Phase 6) bekommt jeder Slice eine frische Session mit PRD + Slice-Datei.
6. **Struktur vor Styling, Richtung vor Menge.** IA und Flows kommen vor dem Visual Design des Ganzen. Bei `hifi`/`code` reicht ein Flow-Gerüst, um die Designrichtung auf 2–3 Leitscreens festzulegen (Phase 4a) – vollständige Flows, Slices und Screens folgen auf einer freigegebenen Sprache (FB-014).
7. **Alles ist Komponente (Atomic Design).** Screens sind Komponenten; Präsentation und Prototyp nutzen Instanzen. Struktur wächst in **zwei Ausbaustufen**: flach bis zum Freeze (Tokens, Atoms, Molecules, Screens mit Auto Layout, höchstens 3 Instanz-Ebenen), voll danach (Organisms, Templates, Slots). Breiten folgen Container oder Inhalt (FILL/HUG). Soll-Struktur: `knowledge/rubrics/component-architecture.md`.
8. **DESIGN.md ist Quelle, Figma ist abgeleitet.** Tokens fließen DESIGN.md → Figma-Variablen, nie umgekehrt (Drift-Schutz).
9. **Markdown sauber halten:** Leerzeile vor jeder Tabelle; Frontmatter ist valides YAML – geprüft mit `bin/check-md.py` vor jedem Commit. String-Werte mit Doppelpunkt, Komma oder Sonderzeichen immer in Anführungszeichen (Obsidian/Dataview brechen sonst).
10. **Entscheidungen sind sichtbar.** Jede nicht-triviale Design-Entscheidung → Design Decision Record (DDR).
11. **System und Projekt getrennt.** Projekt-Spezifika gehören ins Projekt-Repo. Verbesserungen am Prozess wandern per Commit + CHANGELOG zurück nach `design-ops`.
12. **Entscheidungen als Fragebogen.** Stehen zwei oder mehr Entscheidungen an (Triage, Maßnahmen, Varianten, offene Fragen), fragt der Agent sie automatisch als interaktiven Fragebogen ab (Fragebogen-Werkzeug des Agenten, siehe „KI-Werkzeuge“: je Runde bis 4 Fragen mit 2–4 Optionen, Empfehlung zuerst mit „(empfohlen)“, Freitext immer möglich; mehr Punkte → mehrere Runden). Nicht beantwortete Punkte entscheidet der Agent nicht selbst – er fragt nach oder führt sie als offen. Ohne Fragebogen-Werkzeug: nummerierte Liste, je Punkt eine Empfehlung.
13. **Sicherungspunkte.** Git-Commit im Projekt **am Phasenende** (Titel „Phase <n>: …“; Phase 7 beim Design-Freeze) – im System `design-ops` je Version. In Figma eine **benannte Version** am Ende jeder Session, die Figma geändert hat, und als „vorher“-Version vor großen Umbauten (Figma-MCP-Werkzeug `save_file_version`, Titel „<Phase/Runde> · <Kurz>“, Beschreibung mit letztem Commit; `figma.saveVersionHistoryAsync` wirkt in `use_figma` nicht); Titel in der Log-Zeile von `STATUS.md`. Entfernte Sicherung: das System in einem privaten GitHub-Repo (je Version gepusht) plus eine bereinigte öffentliche Fassung (`bin/dops-export-public.py`); Projekte optional in einem privaten Repo (`dops-grill` fragt), Push nach jedem Phasen-Commit.
14. **Sprachneutral.** Was die KI liest, ist Englisch (Skills, `AGENTS.md`, Wissensbasis); Chat, Projekt-Dokumente, Figma-Texte und Skriptausgaben sind in der eingestellten Sprache (`bin/dops-config.py`: Systemsprache → `~/.config/design-ops/config` → Projekt `STATUS.md` → `language`). Kennungen, die Skripte lesen, sind englisch und fest; deutsche Namen bleiben als Alias gültig – `knowledge/identifiers.md`.

---

## Phasenmodell

| Phase | Ziel | Artefakt(e) | Skills |
|---|---|---|---|
| 0 Setup | Projekt aus Template erzeugen | `AGENTS.md`, `STATUS.md` | `new-project.sh` |
| 1 Discovery | (optional zuerst Desk-Research: Domäne, Anbieter, Standard-Funktionen, Suchabsichten, Screens) · Scope, Zielgruppe, Rollen, Domäne klären | `docs/research/`, `docs/01-brief.md`, `docs/CONTEXT.md`, `docs/01-personas.md` | **`dops-research`**, `dops-grill`, `design:user-research` |
| 2 Produktdefinition | Anforderungen, Plattform, Rollen-/Rechte-Matrix, Statusmodell | `docs/02-prd.md` | `dops-grill` (Fortsetzung), `product-management:write-spec` |
| 3a Flow-Gerüst – Arbeitsweg `hifi`/`code` | IA in wenigen Zeilen, Kernflows als Liste, **Auswahl von 2–3 Leitscreens**, die das visuelle Vokabular abdecken | `docs/03-flows.md` → Key screens | `dops-slices` (Modus 3a), `methods/key-screens.md` |
| ↳ Handoff #1 (`hifi`/`code`) | Kontext leeren | `handoffs/H1-*.md` | `dops-handoff` |
| 3 Flows & Slices (`hifi`/`code`: nach 4a) | User-Flows, IA, priorisierte vertikale Slices | `docs/03-flows.md`, `docs/stories/S*.md` | `dops-slices` |
| ↳ Handoff #1 (`lofi-hifi`) · #3 (`hifi`/`code`) | Kontext leeren | `handoffs/H1-*.md` | `dops-handoff` |
| 3b Struktur (Low-Fi) – nur Arbeitsweg `lofi-hifi` | Wireframes in Graustufen mit echten Begriffen, Auto Layout und Komponenten; Screens als Komponenten-Sets mit allen Zuständen, Flows als Schrittfolgen; Runden L1, L2 (Kritik ohne Stil-Regeln); Übergang zu Hi-Fi **ohne Neubau** (gleiche Komponenten-Namen und Variablen-Rollen) | Figma „Wireframe-Kit“, „Screens“, „Flows“; `reviews/L<n>.md` | **`dops-wireframe`**, `figma-wireframe-kit.js`, `figma-state-coverage.js`, `dops-critique` (Umfang `lofi`) → `dops-review` |
| 4 Visual Foundation | **Moodboard** (eigene Referenzen oder im Dialog entwickelt mit KI-Recherche, Screenshots, Figma-Moodboard) → Stilanalyse → Werte, Farben, Typo, Spacing, Effekte, Komponenten-Regeln | `docs/moodboard/`, `docs/DESIGN.md`, `docs/tokens.json`; Ort: `STATUS.md` → `moodboard` (`both` Standard: Design-Tool führt, Vault-Minimum) | **`dops-moodboard`**, `frontend-design`, `design:design-system` |
| 4a Leitscreens – `hifi`/`code` (optional `lofi-hifi`) | **Designrichtung** auf 2–3 Leitscreens in Hi-Fi mit echten Inhalten; Runden K1–K3 über Figma-Kommentare; bei der **Richtungs-Freigabe** einmal abgleichen: DESIGN.md final, Richtungs-DDR, PNG-Exporte; Screens werden in 5b/6 geerntet | Figma „Key Screens“, `docs/key-screens/`, `docs/DESIGN.md` 1.0.0, `reviews/K<n>.md` | **`dops-keyscreens`**, `dops-critique` (optional) |
| ↳ Handoff #2 (`hifi`/`code`) | Kontext leeren | `handoffs/H2-*.md` | `dops-handoff` |
| 5 Content | UX-Copy, Beispieldaten, Bildsprache | `docs/05-content.md` | `design:ux-copy` |
| 5b Komponenten-API | Für jede Komponente Properties, Varianten, Slots, Variablen, Zustände festlegen – **vor** dem Bau; Freigabe durch Designer | `docs/DESIGN.md` → Komponenten-API | `rubrics/component-architecture.md` |
| 6 Screens | Komponenten **nach API** bauen, dann Screens durch Konfiguration – **Ausbaustufe 1**: Tokens → Atoms → Molecules → (gemeinsame Organisms ohne Slots) → Pages (Screens als Komponenten-Sets, Auto Layout, Breiten FILL/HUG); Organisms, Templates und Slots erst in Stufe 2 nach dem Freeze | Figma-Library, Seite „Screens", Slice-Seiten mit Instanzen | `figma-use`, `figma-generate-library`, `figma-generate-design` |
| 7 Refinement | Runden R1, R2 …: unabhängige Kritik gegen Rubriken + Doku, Designer-Kommentare, Triage, Umsetzung, Doku nachziehen | `reviews/R<n>-befunde.md`, `reviews/R<n>.md`, aktualisierte Stories/DDRs | `dops-critique` (Prüfer, eigene Session) → `dops-review` (Umsetzer, eigene Session) |
| ⛔ Design-Freeze | keine offenen Befunde Grad ≥ 3; Produkt-Screens ändern sich danach nur bei echten Fehlern; danach **Ausbaustufe 2** (Organisms, Templates, Slots – ohne optische Änderung) | Eintrag in `STATUS.md`, `ausbaustufe: 2` | `dops-review` (Ausbau-Schritt) |
| 8 Präsentation | Story, Inhalte und Gestaltung der Präsentation; Anforderungen, Personas, Entscheidungen, UX Thinking; Screens und Detailansichten als **Instanzen der Screen-Komponenten** (live, ohne Overrides); PDF-Export | Figma-Seite „Präsentation", PDF | `rubrics/presentation.md`, `figma-check-prototype.js` (Pflicht) |
| 9 Prototyp (optional) | klickbarer Kernflow auf den Produkt-Seiten | Figma-Prototyp | – |

**Verifikation:** Nichts gilt als erledigt, was nicht gemessen ist – Struktur-, Visual- und Prototyp-Prüfskripte in `bin/`; wiederholt gemeldete Fehlerklassen stehen in `reviews/regressions.md` und werden jede Runde geprüft.

**Arbeitsweg (Fidelity)** – gewählt in `dops-grill` Block 5b, `STATUS.md` → `fidelity`:

| Weg | Phasenfolge | Wann |
|---|---|---|
| `lofi-hifi` | 0–3 → H1 → **3b** (L1, L2) → 4 → (4a optional) → 5 → 5b → 6 → 7 → 8 | Struktur, Abläufe oder Zustände unsicher; mehrere Rollen; frühe Stakeholder-Runden |
| `hifi` | 0–2 → **3a** → H1 → 4 → **4a** (K1–K3) → H2 → 3 → H3 → 5 → 5b → 6 → 7 → 8 | Struktur klar, Zeit knapp; Richtung zuerst auf Leitscreens |
| `code` | 0–2 → **3a** → H1 → 4 → **4a** als HTML → H2 → 3 → H3 → (3b als HTML) → 5 → 5b → 6 im Code → 7 → 8 | Ergebnis wird ohnehin Code. Kommentare im Browser mit **pinpoint** (gleiche Review-Kette wie bei Figma). **Lücke:** Figma-Prüfskripte greifen nicht, Code-Prüfwerkzeuge (axe, Tokens → CSS) sind Roadmap |

**Design-System** – vorhandenes (welches) oder eigenes: vorläufig in `dops-grill` Block 5c, endgültig als DDR nach der Abdeckungsprüfung in `dops-slices`; `STATUS.md` → `design_system`, Folgen für Phase 3b–7 in `knowledge/methods/design-system-choice.md`.

**Gestaltungsprofile:** Haus-Regeln haben einen Kern (immer) und Profile (`business-app`, `expressive`, …), die je Projekt in `STATUS.md` gewählt werden – `knowledge/house/README.md`.

**Regelbudget:** Neue Regeln sind regulär erst mit Beleg aus ≥ 2 Projekten oder einer Norm – sonst `[Kandidat]` (geprüft, aber höchstens Grad 2). `bin/rule-audit.py` misst Bestand, Dubletten, Ladegewicht und welche Regeln in Projekten zitiert werden; `dops-retro` befördert oder streicht.

**Zeiterfassung:** `dops-start` vermerkt den Session-Start in `zeit.log`, die Skills tragen am Ende Phase und die aktiven Minuten ein; `bin/dops-time.py --apply` schreibt „Ist h“ neben „Plan h“ in `STATUS.md`. Die Retro bewertet Kosten neben Qualität.

**Feedback & Retro:** `feedback/README.md` – Notizen per `bin/dops-feedback` oder in Obsidian (`feedback/inbox.md`), Einarbeiten im System mit **`dops-improve`** (Doppelklick `start.command` in diesem Repo; Regeln in `AGENTS.md`), Retro am Projektende mit `dops-retro`; jede Maßnahme mit FB-ID im CHANGELOG, Wirksamkeit im nächsten Projekt geprüft. Die Zahlen der Retro liefert `bin/retro-data.py`: Es führt Figma- und pinpoint-Kommentare, Stories, DDRs und Zeiten zu festen Kennzahlen zusammen (im ersten Anlauf passend, Runden je Thread, Ursachen). So lassen sich Projekte vergleichen und Maßnahmen prüfen. `dops-handoff` ergänzt je Session höchstens drei Beobachtungen, und nur, wenn es sich lohnt.

**Refinement-Regeln:** Prüfer und Umsetzer sind getrennte Sessions (keine Selbstbewertung). Kommentar-Konvention: `reviews/README.md`. Wissensbasis: `knowledge/INDEX.md`. Max. zwei Runden vor dem Freeze, sofern das Abbruchkriterium erfüllt ist.

Status-Werte in `STATUS.md`: `offen` · `in Arbeit` · `Review` · `abgeschlossen`.

---

## Nutzung

```bash
# Neues, eigenständiges Projekt anlegen
./new-project.sh <projekt-slug> "<Projektname>"
```

`./install.sh` (globale Skill-Links) ist nur noch für Projekte von vor 1.4.0 nötig; die Wartungs-Skills (`dops-improve`, `dops-retro`) verlinkt dieses Repo selbst.

### Eigenständige Projekte (seit 1.4.0)

Jedes neue Projekt bekommt eine eigene Kopie des Systems mit fester Version und läuft ohne dieses Repo – auf einem anderen Rechner, bei anderen Personen oder in der Cloud:

```
mein-projekt/
├── .design-ops/       # skills, bin, knowledge, VERSION – nicht bearbeiten
├── .claude/skills/    # relative Links auf .design-ops/skills (Claude Code)
├── .agents/skills/    # dasselbe für Antigravity und andere Agenten
├── AGENTS.md · STATUS.md · docs/ · reviews/ …
```

- **Parallel arbeiten:** Jedes Projekt behält seine Version; eine Änderung hier wirkt nicht auf laufende Projekte.
- **Aktualisieren** (im Projekt, wann du willst): `python3 .design-ops/bin/dops-vendor.py --update`, danach committen. Geholt wird die beim Anlegen vermerkte Quelle oder `--from <Pfad|Git-URL>`. Von Hand geänderte Dateien stoppen das Update. `--status` zeigt Version und Änderungen.
- **Nicht enthalten:** MCP-Server (Figma), Anmeldungen und Tokens – die richtet jede Person selbst ein; `.design-ops/bin/dops-doctor.py` zeigt, was fehlt.
- **Feedback** bleibt im Projekt (`feedback/`), bis `dops-improve` es hier übernimmt.
- **Globale Skills:** In Claude Code haben Skills in `~/.claude/skills` Vorrang vor gleichnamigen Projekt-Skills. Sobald kein älteres Projekt sie mehr braucht: `./install.sh --unlink`.
- **Älteres Projekt nachrüsten:** `python3 bin/dops-vendor.py <projekt>`, danach in dessen `AGENTS.md` und `start.command` `$DOPS_HOME` = `.design-ops` setzen.
- **Systeme:** macOS und Linux, jede Shell (bash, zsh, fish …) – nötig sind nur Python 3 und Git. Unter Windows WSL verwenden; Windows direkt wird noch nicht unterstützt.

Danach im Projektordner den KI-Agenten starten. `AGENTS.md` lädt Prozess und Status automatisch.

**Agent starten:** Doppelklick auf `start.command` im Projektordner (macOS) oder dort `./start.command` in einer beliebigen Shell (macOS, Linux). `./start.command --tmux` öffnet je Projekt eine eigene tmux-Sitzung und kehrt beim nächsten Mal dorthin zurück – praktisch auf einem Server, weil der Agent beim Schließen des Fensters weiterläuft. Liegt `prompts/next.md` vor, wird er als erster Prompt übergeben und archiviert als `prompts/done/JJJJMMTT-HHMM_<titel>.md`.
**Prompt-Konvention:** Die erste Zeile eines Prompts ist sein Titel (z. B. „Refinement R1 – Umsetzung, Teil 2: Triage und Fixes") – daraus entsteht der Archivname. `dops-handoff` legt den Startprompt der nächsten Session automatisch als `prompts/next.md` ab.

**Session-Einstieg (jede neue Session):**
> Lies `STATUS.md` und den darin referenzierten letzten Handoff. Arbeite mit der dort genannten nächsten Phase weiter.

---

## KI-Werkzeuge (werkzeugneutral, seit 0.8.0)

design-ops hängt an keinem bestimmten KI-Werkzeug: Prozess, Wissen und Vorlagen sind Markdown, Prüfskripte laufen im Terminal, Figma-Skripte über den Figma-MCP-Server. Skills und Regeln nennen **Fähigkeiten**; die Zuordnung je Werkzeug steht nur hier (FB-011).

| Fähigkeit | Claude Code | Antigravity | anderes Werkzeug |
|---|---|---|---|
| Loader (Regeln) | `CLAUDE.md` → importiert `AGENTS.md` | liest `AGENTS.md` direkt | `AGENTS.md` (Standard vieler Agenten) oder Datei, die darauf verweist |
| Skills | `.claude/skills/` (Projekt) bzw. `~/.claude/skills/` (global) | `.agents/skills/` (Projekt) bzw. `~/.gemini/config/skills/` (global) | Ordner mit `SKILL.md`; Pfad per `DOPS_SKILL_DIRS` an `install.sh` |
| Skill aufrufen | `/dops-…` | Skill-Namen im Prompt nennen (Auswahl über die Beschreibung) | Skill-Namen nennen |
| Start mit Prompt | `start.command`, Prompt wird übergeben | `DOPS_AGENT=agy` (CLI) oder `app:Antigravity` (IDE) – Prompt in der Zwischenablage | `DOPS_AGENT=<befehl>` bzw. `app:<App>` |
| Fragebogen-Werkzeug (Prinzip 12) | `AskUserQuestion` | falls nicht vorhanden: nummerierte Liste mit Empfehlung je Punkt | ebenso |
| Websuche, Seitenabruf | WebSearch, WebFetch | integrierte Suche des Agenten | integrierte Suche |
| Browser (Screenshots) | Claude in Chrome, eingebauter Browser, Playwright | Browser-Agent von Antigravity | Playwright o. ä. |
| Figma lesen/schreiben | Figma-MCP (`use_figma`) + Figma-Plugin-Skills | Figma-MCP-Server einrichten (`use_figma`) | Figma-MCP-Server |
| Kommentare auf Code-Designs | **pinpoint** (`npm install -g github:tom-binder/pinpoint`, geprüft von `dops-doctor.py --only pinpoint`) – Proxy/Static-Server mit Browser-Overlay, CLI für Agenten | gleich | gleich (Node ≥ 18) |
| Kommentare kommen live in der Session an | **Channels** (Research Preview): `bin/figma-channel.py` für Figma, `pinpoint channel` für Code-Designs – siehe unten | – (Abfrage mit `figma-comments.py` / `pinpoint list`) | – |

**Voraussetzungen einrichten:** `bin/dops-doctor.py` prüft je Werkzeug Python, Git, die dops-Skills, den Figma-MCP-Server, Figma-Skills und das Figma-Token und richtet Fehlendes ein – eigene Skills ohne Rückfrage, MCP-Server/Plugins nach „j“ (Claude Code: `claude mcp add`/`claude plugin install`; Antigravity: `agy mcp add` bzw. Eintrag in `~/.gemini/config/mcp_config.json` mit Sicherung), Tokens nie automatisch. `start.command` ruft es beim Start auf (einmal je 24 h); Agenten fragen im Chat und rufen dann `--fix --only <id> --yes`.
**Werkzeug wählen:** `DOPS_AGENT` (Umgebung) oder dauerhaft `python3 bin/dops-config.py set agent agy`; Standard `claude`.

**Figma-Kommentare live (Claude-Code-Channel).** `bin/figma-channel.py` beobachtet die Kommentare einer Figma-Datei und schiebt sie in eine laufende Claude-Code-Session – kein `/loop`-Polling in der Session. Eine **Runde** geht raus, wenn die Designerin oder der Designer 5 Minuten nichts Neues kommentiert hat (`--settle`), oder sofort, wenn ein Kommentar oder eine Antwort **„claude los“** / „claude go“ sagt (`--trigger`). Eine **Antwort im Thread** kommt nach Sekunden an, so wird der Thread zum Chat. Rückmeldung in Figma: Reaktion **👀** = übernommen, **✅** = umgesetzt, **❓** = Rückfrage im Thread; Antworten des Agenten beginnen mit **🤖** (die ignoriert der Channel, er antwortet sich also nie selbst). Nur Kommentare von `--authors` kommen in der Session an: Sonst könnte jeder, der in der Datei kommentieren darf, den Agenten steuern. Nimm Figma-Nutzer-IDs, keine Anzeigenamen (einen Namen kann jeder übernehmen); der Standard `me` (Besitzer des Tokens) braucht das Token-Recht `current_user:read`, sonst lässt der Channel nichts durch und sagt, warum. Ein einzelnes „claude los“ ohne Neues bekommt trotzdem eine Antwort. Token: `FIGMA_PAT` oder die Datei `~/.config/design-ops/figma-pat` (chmod 600). Einrichtung im Projekt:

```json
{ "mcpServers": { "figma": { "command": "python3", "args": ["<DOPS_HOME>/bin/figma-channel.py", "--file-key", "<KEY>", "--authors", "<FIGMA_USER_ID>"] } } }
```

dann `claude --dangerously-load-development-channels server:figma` (eigene Channels laufen nur als Entwicklungs-Channel in einer interaktiven Session; Claude Code fragt bei jedem Start nach; mit `--remote-control "<projekt>"` zusätzlich vom Handy oder Browser steuerbar). Gleiches Muster für Code-Designs: `pinpoint channel`.

**Dauer-Session (Server, Remote Control).** Läuft die Session dauerhaft – etwa auf einem Server mit Channel, gesteuert per Remote Control –, wird sie zwischen den Phasen nicht beendet: Jeder Neustart verlangt dort eine Bestätigung am Server. Stattdessen in der App `/clear`, dann „nächste Phase“ – der Agent ruft `bin/dops-start --in-session` auf, das wie `start.command` `prompts/next.md` archiviert und den Start in `zeit.log` einträgt, und arbeitet den Prompt ab. Die Umgebungsvariable `DOPS_LIVE=1` (im Startskript der Session) sagt `dops-handoff`, dass es diesen Weg statt „Session beenden“ empfiehlt.

## Sprache (seit 1.0.0)

| Was | Sprache | Einstellung |
|---|---|---|
| Skills, `AGENTS.md`, Wissensbasis, Code-Kommentare | Englisch | fest |
| Chat | `chat_language` | `python3 bin/dops-config.py set chat_language de` |
| Projekt-Dokumente, Figma-Kommentare und -Beschriftungen, Skriptausgaben (Deutsch/Englisch, sonst Englisch) | `docs_language` | `python3 bin/dops-config.py set language de-AT`; je Projekt `STATUS.md` → `language` |
| UI-Texte des Produkts | UI-Sprache aus dem PRD | `dops-grill` |

Ohne Einstellung gilt die Systemsprache (macOS). `python3 bin/dops-config.py show` zeigt die aufgelösten Werte samt Datums- und Zahlenformat und `dops_home`. Neue Projekte starten mit englischen Vorlagen; `dops-grill` übersetzt sie einmal in `docs_language` und lässt die Kennungen unverändert. Andere Ablageorte: `dops-config.py set dops_home <Pfad>`; Projekte mit eigener Kopie nutzen immer diese Kopie.

**Hinweis:** Regeln und Rubriken sind mit Claude erprobt. Ein Projekt bleibt bei einem Werkzeug; die Retro vergleicht Qualität und Zeit je Werkzeug. Die Prüfskripte messen unabhängig vom Modell.

---

## Struktur

```
design-ops/
├── README.md            # dieses Dokument
├── CHANGELOG.md
├── install.sh           # globale Skill-Symlinks (Wartung, ältere Projekte) + git init; --unlink entfernt sie
├── new-project.sh       # eigenständiges Projekt aus templates/project erzeugen
├── templates/project/   # Projekt-Skelett
├── skills/              # eigene Skills (Präfix dops-)
├── knowledge/           # Wissensbasis (Englisch): Rubriken, Haus-Kern, Gestaltungsprofile, Standards (Index: knowledge/INDEX.md, Kennungen: knowledge/identifiers.md)
├── README.de.md         # diese Datei (deutsch); README.md = englische Fassung
├── AGENTS.md            # Loader für Wartungs-Sessions (Regeln für Systemänderungen), werkzeug- und sprachneutral (Englisch)
├── CLAUDE.md            # importiert AGENTS.md (Claude Code)
├── start.command        # Doppelklick: KI-Agent im System-Repo (Prompt aus prompts/next.md)
├── feedback/            # Feedback-Eingang, FB-Dateien, Retros (README dort)
└── bin/                 # Werkzeuge: dops-start, dops-feedback, dops-time.py, figma-comments.py, figma-channel.py, check-md.py, ddr-index.py,
                         #   rule-audit.py, retro-data.py, state-matrix.py, figma-visual-audit.js, figma-structure-audit.js,
                         #   figma-check-prototype.js, figma-state-coverage.js, figma-wireframe-kit.js, figma-moodboard.js,
                         #   figma-save-version.js (veraltet), refs-check.py, dops-doctor.py, dops-config.py, dops_i18n.py, dops-export-public.py,
                         #   dops-vendor.py (Systemkopie in Projekten: anlegen, aktualisieren, Status), dops-new.py (Logik von new-project.sh)
```

## Externe Skills (bei Bedarf laden)

- Figma: Figma-MCP-Server im jeweiligen Werkzeug einrichten (siehe „KI-Werkzeuge“); in Claude Code zusätzlich das Plugin `claude plugin install figma@claude-plugins-official` (Skills figma-use, figma-generate-design, figma-generate-library, figma-code-connect). Schreiben erfordert Full Seat.
- Matt Pocock (Referenz/Inspiration): `npx skills@latest add mattpocock/skills` – nur bei Bedarf einzelne Skills; `dops-*` sind design-spezifische Forks.

## Roadmap System

- [x] v0.2: Refinement-Phase, `dops-critique`, `dops-review`, Wissensbasis, Kommentar-Werkzeug
- [ ] v0.2.x: `dops-present` (Präsentation aus Repo-Artefakten, Quellenangabe je Folie), Feedback-Eingang `feedback/`
- [x] v0.6: Arbeitsweg (Low-Fi → Hi-Fi · Hi-Fi · Code) und Design-System zu Projektbeginn, Phase 3b Low-Fi, Regelbudget, Zeiterfassung
- [ ] v0.3: `dops-design-md`, Token-Sync DESIGN.md → Figma-Variablen, `standards/` + `platforms/` befüllen, Code-first-Prüfwerkzeuge (axe, Tokens → CSS) – Voraussetzung für einen vollwertigen Arbeitsweg `code`
- [ ] v0.3: Token-Sync DESIGN.md → Figma-Variablen
- [ ] v0.4: Paketierung als Plugin (offene Agent-Plugin-Spezifikation: Skills + MCP), werkzeugübergreifend
- [ ] Retrospektive nach jedem Projekt → CHANGELOG
