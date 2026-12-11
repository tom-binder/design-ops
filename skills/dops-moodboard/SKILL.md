---
name: dops-moodboard
description: "design-ops phase 4: defines a project's style – with the designer's references (mode A) or without: interactively from the project requirements with own reference research, screenshots and a Figma moodboard (mode B). Derives the style from references – links, screenshots, files, third-party DESIGN.md, Figma or Miro moodboards. Analyses each reference along fixed dimensions, links it with the designer's comments, synthesises patterns and, after approval, writes tokens and do/don't into docs/DESIGN.md. Use for \"moodboard\", \"define style\", \"references\", \"this is how it should look\", \"Moodboard\", \"Stil festlegen\", \"Referenzen\", \"so soll es aussehen\"."
---

# dops-moodboard – from moodboard to style

**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents (`refs.md`, `DESIGN.md`, DDRs) and Figma text (moodboard cards, labels) in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`.

## Precedence (important)
**Core** (`knowledge/house/`) > **project style** (moodboard → `docs/DESIGN.md`) > **profile defaults** (`knowledge/profiles/`).
The moodboard may override profile rules (e.g. gradients in a business app), but **never** the core (legibility, accessibility, precision, component architecture). Every deviation from the profile → short DDR.

## Where the moodboard lives (FB-014.3)
Ask once at the start (questionnaire) unless `STATUS.md` → `moodboard` is set; write the answer there:
- **`both`** (default, recommended) – the design tool leads (Figma page `Moodboard`, or another named whiteboard/design tool): curating, commenting, discarding happen there. The vault keeps only the **vault minimum**.
- **`tool`** – only the design tool; the vault minimum is still written at the approval (otherwise nothing survives without the file).
- **`vault`** – as before: `refs.md` fully maintained, design tool optional.

**Vault minimum** (enough to continue the design and concept without the specific Figma file): `refs.md` with one row per reference – ID, local screenshot (`Image`), source, origin, why chosen, the designer's like/dislike, status; `DESIGN.md` (style origin with M-IDs); DDRs; exports (`docs/key-screens/`). No mirroring of layout, card text or discussions.
**Reconcile once at the approval**, not per comment: read the design tool's comments (Figma: `figma-comments.py list`; other tools: export or screenshot), carry decisions into `refs.md` and the synthesis.

## Choose mode
- **Mode A – the designer has references** (links, screenshots, files, Figma/Miro): continue with "Collect inputs".
- **Mode B – no references yet:** first "Develop the style in dialogue", then continue like mode A with the confirmed references.
- A mix is normal: the designer's references + additions from research.

## Mode B – develop the style in dialogue
Method and sources: `$DOPS_HOME/knowledge/methods/style-definition.md`. Role: **senior visual & UX designer** – proposes, justifies, disagrees; the designer decides. One question per message, always with options and a recommendation – as an interactive questionnaire (questionnaire tool, recommendation first); several independent small decisions (e.g. comments on several references) bundled, up to 4 per round.
1. **Starting point:** derive from brief, personas, context of use, profile, CI, competition (without asking) and show it in 5–8 sentences.
2. **Brand attributes:** have the designer choose 5 desired and 3 undesired adjectives (list with a proposal).
3. **Style axes:** propose 1–5, the designer corrects.
4. **Present three contrasting style directions** (name, stance, axes, typography, colour, imagery, risk). The designer chooses, mixes or discards.
5. **Research references** (8–15, curated) for the chosen direction – procedure as in `dops-research` mode Screens; review an existing `docs/research/screens.md` first: WebSearch/WebFetch; **screenshots via the agent's browser tool** (browser extension, built-in browser or Playwright or similar), saved in `docs/moodboard/files/` as `M<nn>-<slug>.png` with source and date. In `refs.md` with origin "AI suggestion" (in `docs_language`), column **`Image` with a thumbnail** (`![M01\|120](files/M01-<slug>.png)`), "Why chosen" filled in, "Like/dislike" empty.
6. **Figma moodboard** (`moodboard: both`/`tool`: always; `vault`: optional – via the Figma MCP server with `use_figma`): fill `$DOPS_HOME/bin/figma-moodboard.js` with the references → page `Moodboard`, one section per direction, cards with image, rationale, link (card text in `docs_language`). Without a public image URL a placeholder remains – then drag the screenshot in.
7. **This or that:** 3–6 side-by-side comparisons on open points (references or small style samples).
8. **Get confirmation:** the designer comments on the references – with `both`/`tool` preferably as Figma comments (`C:`, `D:`) on the cards, otherwise in `refs.md` or chat. Only confirmed references go into the synthesis; reconcile into `refs.md` before the synthesis.

## Collect inputs
1. Read `docs/moodboard/refs.md` and `docs/moodboard/files/`; store images/files handed over in chat there and enter them in `refs.md` (ID `M01` …, column `Image` with a thumbnail). If the `Image` column is missing (older projects: `Bild` is accepted as an alias), add it after `ID`.
2. Per source:
   - **Image/screenshot/PDF:** look at it directly.
   - **Link:** fetch the page; if possible save a screenshot (browser tool) in `files/`, otherwise evaluate text/structure and note that.
   - **Third-party DESIGN.md:** read tokens and rules – as reference, not as template.
   - **Figma:** screenshot of the frame via Figma MCP, `get_variable_defs` if needed.
   - **Miro:** via a Miro connection if available; otherwise request an export (PNG/PDF).
3. If a reference lacks the designer's comment ("like / dislike / area"): **ask** – one question, with a suggestion of what stands out about the reference.

## Analyse (per reference, short and concrete)
Colour (palette, contrast, gradients) · typography (family character, display scale, tracking, weights) · layout & grid (columns, alignment, asymmetry) · shape & radius · imagery (photo/illustration/3D, light, cropping) · effects & depth (shadows, glass, blur, grain) · density & white space (rhythm, section spacing) · motion (if visible) · tone of the copy.
Measure what is measurable (colours as hex, size ratios, contrast of text on image).

## Synthesis → proposal
1. **Common patterns** across the positively commented references; **exclusions** from the negative ones.
2. **Name tensions** (e.g. "M02 very dense, M05 very airy") and present them as a question.
3. **Style profile in 5–8 sentences** + check the **profile choice** (`business-app`, `expressive`, mixed per area).
4. **Derivation for `docs/DESIGN.md`:** token proposals (colours, type/display scale, radii, effects as named tokens, section rhythm) and do/don't – each rule with its origin (`M03, M07`).
   - **Existing design system** (`STATUS.md` → `design_system` ≠ custom): theming **within** the DS tokens – mapping brand → DS token in `DESIGN.md` → "Design system foundation"; justify whatever the DS cannot provide as an extension.
   - **After low-fi** (`fidelity: lofi-hifi`): the role names of the wireframe kit (`Color`: bg, surface, surface-muted, border, text, text-muted, primary, on-primary, focus, danger; `Spacing`; `Radius`; text styles `Title` · `Heading` · `Body` · `Small` · `Label`) get real values – keep the names or apply the renaming in Figma in one step, so the wireframes become hi-fi without rebuilding.
5. Optional: **2–3 style samples** (hero, card, form row) in Figma on page "Moodboard › Style samples" or as HTML – for the decision, not as a screen.
6. The designer approves → adopt into `docs/DESIGN.md` (section "Style origin" with reference IDs), `refs.md` status "adopted into DESIGN.md" (in `docs_language`), deviations from the profile as DDR.
   - **`fidelity: hifi`/`code`** (and `lofi-hifi` with 4a): tokens are a **draft** (`DESIGN.md` → `version: 0.1.0`); they become final at the direction approval in phase 4a (`dops-keyscreens`). Skip the optional style samples in step 5 – the key screens replace them.

## Limits
AI-found references are suggestions, not requirements – no rule without the designer's confirmation. Align research with the starting point and axes first (otherwise the current trend wins). Respect the sources' terms of use, no automated access to login areas. Adopt qualities, not works: no logos, no colour combinations of well-known brands as identity, no illustrations or layouts 1:1. The designer's recurring preferences across projects → propose in the retro as a candidate for the profile.

## Wrap-up
`STATUS.md` (log, profile, `moodboard`, next step: `hifi`/`code` → "Phase 4a with `dops-keyscreens`", `lofi-hifi` → phase 5 or 4a if chosen), `python3 "$DOPS_HOME/bin/refs-check.py" docs/moodboard/refs.md --fix` (every reference with a thumbnail), `python3 "$DOPS_HOME/bin/check-md.py" --fix .`, time `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase 4`, commit "Phase 4: moodboard and style" (phase end); if the Figma moodboard was created or changed: named Figma version with the Figma MCP save-version tool (`save_file_version`) – "4 · Moodboard" (in `docs_language`). With `hifi`/`code` phase 4a usually follows in the same session (no handoff in between).
