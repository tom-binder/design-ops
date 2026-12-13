# design-ops feedback inbox

German edition: README.de.md

> How the designer gives feedback to the system – and how it turns into verifiable improvements.

## Three ways

| When | How | Where to |
|---|---|---|
| **During a project** – something stands out, without breaking the flow | Terminal: `dops-feedback "Spacing in SC-07 uneven again"` (or append directly in Obsidian) | `feedback/inbox.md` (timestamp + project added automatically) |
| **Project end** – looking back | In the AI agent: "Retro for <project>" → skill `dops-retro` | `feedback/FB-<nnn>-<project>.md` + `feedback/RETRO-<nnn>-<project>.md` |
| **Any time, fundamental** – a wish for the system | In Obsidian (vault `design-ops`) write into `feedback/inbox.md`, or `dops-feedback "…"` | `feedback/inbox.md` |
| **Processing** – have the inbox and wishes implemented | Double-click `design-ops/start.command` → skill `dops-improve` (prompt optionally in `design-ops/prompts/next.md`) | FB file, changes, `CHANGELOG.md`, new version |

Process feedback does **not** belong in Figma comments (those are for the product). The tool is freely selectable (README → "AI tools") – everything happens in the system itself: note (inbox), process (`dops-improve`), evaluate (`dops-retro`).

Feedback notes and FB files are written in the language of the person giving the feedback; they are not translated.

**Projects with their own copy** (`.design-ops`, since 1.4.0): `dops-feedback` and `dops-retro` write into the project's own `feedback/` folder. To bring it into the system, start `dops-improve` in this repo and name the project.

## Lifecycle of a feedback item
`open` → `measure implemented (version)` → `effective` | `needs tightening`
- Every item has an ID (`FB-001.3`), a presumed **cause**, a **measure**, the **place in the system** and the **version**.
- `CHANGELOG.md` names the FB IDs.
- The retro of the **next** project checks with numbers whether the measure worked – only then is it "effective".

## Files
- `inbox.md` – running notes (emptied at the retro and transferred into the FB file)
- `FB-<nnn>-<project>.md` – structured feedback with a status per item
- `RETRO-<nnn>-<project>.md` – evaluation with metrics (comments by cause, repeat offenders)
