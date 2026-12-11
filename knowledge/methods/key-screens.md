# Method: choosing key screens (phase 3a → 4a)

> Origin: FB-014 (project B). Used by `dops-slices` (mode 3a, selection) and `dops-keyscreens` (check, build). A procedure, not a rule – no rule IDs.

## Why
Design direction decided on a few screens with real content is cheaper than direction decided screen by screen during refinement. Key screens fix shell, density, type, colour use and imagery once; slices then apply a known language.

## Selection: 2–3 screens that together cover the vocabulary
Pick from the core flows (phase 3a). Prefer screens that (1) carry the product's core promise, (2) are seen most often, (3) are visually hardest.

Coverage list – every item is covered by at least one key screen or excluded with a reason:

| # | Vocabulary element | Typical carrier |
|---|---|---|
| 1 | App shell / navigation (header, sidebar, tabs, footer) and page grid | home / start screen |
| 2 | Hero or entry area with imagery or headline type | home, landing |
| 3 | Card or tile with media, title, meta, action | overview, list |
| 4 | Dense list or table with numbers / status | list, detail |
| 5 | Detail view with hierarchy (title, key figures, sections) | detail |
| 6 | Form or input area incl. primary action and validation | checkout, settings, slip |
| 7 | Data display (key figures, chart, progress, prices/odds) | dashboard, detail |
| 8 | One state: empty, error, loading or live/changed | any |
| 9 | Overlay: dialog, drawer or sheet | flow step |
| 10 | Responsive: second breakpoint for one screen if layout changes fundamentally | home or list |

## Record (in `docs/03-flows.md` → `## Key screens`)

| Key screen | Flow | Covers (#) | Why this screen |
|---|---|---|---|

Below: excluded items with a reason.

## Not a key screen
- Screens that only repeat covered elements (settings lists, legal pages).
- Pure edge-case states – one state example is enough; the rest belongs to the slices (`rubrics/state-coverage.md`).
