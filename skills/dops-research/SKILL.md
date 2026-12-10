---
name: dops-research
description: "Desk research for design-ops (before phases 1–2 and for phases 3/4): researches a topic's content on the internet – vendors, features and which of them are standard, displayed content and data, what users search for, use cases, pain points, conventions, regulation, improvement opportunities – and collects screenshots with thumbnails. Writes docs/research/<topic>.md and docs/research/screens.md with sources. Use for \"research\", \"what is standard for …\", \"look at the competition\", \"collect screenshots\", unknown domain, \"Recherche\", \"recherchiere\", \"was ist Standard bei …\", \"Wettbewerb anschauen\", \"Screenshots sammeln\"."
---

# dops-research – research topic and screens

> Origin: FB-009.2. Desk research does not replace user research – it provides knowledge about domain and market so that interview, PRD and slices do not guess.

## Modes
- **Content** – domain, vendors, features, content, user tasks, opportunities → `docs/research/<topic>.md`
- **Screens** – screenshots of typical screens and flows → `docs/research/screens.md` + `docs/research/files/R<nn>-<slug>.png`
- Default: both. `dops-moodboard` uses the "Screens" procedure for style references (there IDs `M<nn>` in `docs/moodboard/`).

## Load
**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents (research report, `screens.md`) in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`.
`STATUS.md`, `docs/01-brief.md` and `docs/CONTEXT.md` (if present), existing `docs/research/*`. Tools (README → "AI tools"): the agent's web search and page fetch (more thorough search for niches and current topics), a browser tool for screenshots (browser extension, built-in browser or Playwright or similar). For big questions (> 5 sub-questions) a deep-research skill or mode of the tool may do the source work – the result is transferred into the structure below.

## 1. Clarify the brief (one questionnaire, README principle 12)
With the questionnaire tool (README principle 12), recommendation first, up to 4 questions:
- **Goal:** discovery (before `dops-grill`) · feature check (before/after `dops-slices`) · style (for `dops-moodboard`)
- **Market / region / language** (e.g. AT/DE, German-speaking) and **platform** (web, app, both)
- **Vendors:** propose 5–8 (market leaders, challengers, one best-in-class from an adjacent industry) – the designer adds/removes
- **Timebox:** S (≈ 30 min, 3–4 vendors) · M (≈ 1–2 h, 5–8 vendors, recommended) · L (≈ ½ day, incl. reviews/forums)
Derive guiding questions (5–10) and record them at the top of the report.

## 2. Collect sources (content)
Targeted per guiding question, not broad:
- **Vendor sites, help centres, FAQ, product updates** – show features and terms
- **App Store/Play Store descriptions and reviews**, Trustpilot, forums (e.g. Reddit) – pain points and wishes (short quotes, without names)
- **Search intent:** search suggestions, "People also ask", guide articles, comparison portals – what users search for
- **Tests, comparisons, industry studies**, statistics (with year)
- **Regulation and norms** of the domain (e.g. gambling: player protection, limits, age verification, advertising; accessibility EAA/WCAG)
Every source gets an ID `Q<nn>` with URL, title, kind, retrieval date. Statements in the report refer to `[Q03]` or `[R05]`. Uncertain items as `[ASSUMPTION]`.

## 3. Collect screens (Screens)
- Per vendor the key screens of the core flow: entry/start, list/overview, detail, core action (e.g. bet slip), confirmation, empty/error state, mobile and desktop where available.
- Only **publicly accessible areas**; no logins, no account creation, no bypassing paywalls or blocks; respect terms of use. If a screen is behind a login: use help-centre images, store screenshots or press material and state the origin.
- Save as `docs/research/files/R<nn>-<vendor>-<screen>.png`; enter in `screens.md` (column headers `ID` and `Image` unchanged, other headers and content in `docs_language`):

| ID | Image | Vendor · source | Screen / step | What it shows | Pattern | Date |
|---|---|---|---|---|---|---|
| R01 | ![R01\|120](files/R01-vendor-start.png) | Vendor · URL | Start mobile | Live games on top, odds 1X2 | Live bar | <date> |

- Then `python3 "$DOPS_HOME/bin/refs-check.py" docs/research/screens.md --fix` – every row has a thumbnail, every file exists.

## 4. Evaluate → `docs/research/<topic>.md`
Headings and text in `docs_language`; frontmatter keys, IDs and markers unchanged.
```
---
topic: "<topic>"
date: "<date in docs_language format>"
goal: "discovery | feature-check | style"
market: "<region, language, platform>"
vendors: [<A>, <B>, …]
sources: 0
screens: 0
---
# Research: <topic>
## Guiding questions
## Summary (5–8 sentences: what is standard, where users suffer, where the opportunity lies)
## Vendors (1–2 sentences each: positioning, distinctive feature)
## Feature matrix
| Feature | A | B | C | … | Share | Classification | Evidence |
(✓ present · ◐ partial · – missing; classification: **Expected** ≥ 60 % · **Common** 30–60 % · **Differentiating** < 30 %)
## Content and data (what is shown, in which form, order, formats – per screen type)
## Users: tasks and search intent (use cases as "When …, I want to …, so that …"; frequency/evidence)
## Pain points (from reviews/forums, grouped, with counts)
## Conventions and patterns (with screen IDs)
## Regulation and norms
## Opportunities (improvement over the standard – per opportunity evidence and affected user group)
## Questions for interview and PRD
## Terms (proposals for `docs/CONTEXT.md`)
## Sources (Q-ID · title · URL · kind · retrieval date)
```
The classification in the feature matrix is counted, not estimated. A vendor that could not be checked is listed as "not checked", not as "–".

## 5. Present and hand over
- To the designer: summary, top-5 opportunities, open questions. Decisions (e.g. which "Expected" features go into scope, which opportunities to pursue) as a questionnaire – or explicitly hand over to `dops-grill`.
- Handover: `dops-grill` reads the report before the interview (questions from "Questions for interview and PRD"); `dops-slices` checks the scope against "Expected" (if an expected feature is missing → deliberately as a non-goal in the PRD or as a story); `dops-moodboard` uses `screens.md` as its starting point.
- Adopt terms into `docs/CONTEXT.md` only after confirmation.

## Limits
Desk research is not user evidence: statements about users are "according to reviews/forums", not "users want". Sources with dates; mark those older than 2 years. Do not collect personal data. Screenshots are working material in the project repo – adopt qualities, not works (no logos, layouts or texts 1:1 into the design).

## Wrap-up
`python3 "$DOPS_HOME/bin/refs-check.py" docs/research/screens.md` (OK), `python3 "$DOPS_HOME/bin/check-md.py" --fix .`, `STATUS.md` (log, "Relevant artefacts"), time `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase <1|3|4> --runde research`, no separate commit – the research goes into the commit at the end of phases 1–2 (or of the phase it was done for).
