# Feedback-Eingang design-ops

Englische Fassung: README.md

> Wie die Designerin oder der Designer dem System Feedback gibt – und wie daraus nachweisbar Verbesserungen werden.

## Drei Wege

| Wann | Wie | Wohin |
|---|---|---|
| **Während eines Projekts** – etwas fällt auf, ohne den Fluss zu stören | Terminal: `dops-feedback "Abstände in SC-07 wieder ungleich"` (oder direkt in Obsidian anhängen) | `feedback/inbox.md` (Zeitstempel + Projekt automatisch) |
| **Projektende** – Rückblick | Im KI-Agenten: „Retro für <Projekt>" → Skill `dops-retro` | `feedback/FB-<nnn>-<projekt>.md` + `feedback/RETRO-<nnn>-<projekt>.md` |
| **Jederzeit, grundsätzlich** – Wunsch an das System | In Obsidian (Vault `design-ops`) in `feedback/inbox.md` schreiben oder `dops-feedback "…"` | `feedback/inbox.md` |
| **Einarbeiten** – Inbox und Wünsche umsetzen lassen | Doppelklick `design-ops/start.command` → Skill `dops-improve` (Prompt optional in `design-ops/prompts/next.md`) | FB-Datei, Änderungen, `CHANGELOG.md`, neue Version |

Prozess-Feedback gehört **nicht** in Figma-Kommentare (die sind für das Produkt). Das Werkzeug ist frei wählbar (README → „KI-Werkzeuge“) – alles geht im System selbst: notieren (Inbox), einarbeiten (`dops-improve`), auswerten (`dops-retro`).

Feedback-Notizen und FB-Dateien werden in der Sprache der Person geschrieben, die das Feedback gibt; sie werden nicht übersetzt.

**Projekte mit eigener Kopie** (`.design-ops`, seit 1.4.0): `dops-feedback` und `dops-retro` schreiben in den Ordner `feedback/` des Projekts. Zum Übernehmen `dops-improve` in diesem Repo starten und das Projekt nennen.

## Lebenszyklus eines Feedback-Punkts
`offen` → `Maßnahme umgesetzt (Version)` → `wirksam` | `nachschärfen`
- Jeder Punkt hat eine ID (`FB-001.3`), eine vermutete **Ursache**, eine **Maßnahme**, den **Ort im System** und die **Version**.
- `CHANGELOG.md` nennt die FB-IDs.
- Die Retro des **nächsten** Projekts prüft mit Zahlen, ob die Maßnahme gewirkt hat – erst dann „wirksam".

## Dateien
- `inbox.md` – laufende Notizen (wird bei der Retro geleert und in die FB-Datei übernommen)
- `FB-<nnn>-<projekt>.md` – strukturiertes Feedback mit Status je Punkt
- `RETRO-<nnn>-<projekt>.md` – Auswertung mit Kennzahlen (Kommentare nach Ursache, Wiederholer)
