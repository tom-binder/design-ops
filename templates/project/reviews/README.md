# Review comments in Figma – guide

> **Translate this guide into the project's docs_language when the project starts.** Keep the prefix codes (`D:` `C:` `L:` `E:` `?:` `M:`, `[AI-…]`) and the reply symbols unchanged – scripts read them.
>
> **Source of truth** for the comment convention. The Figma page "Review – Guide" is generated from this file – change it here, not in Figma.

## Purpose
Critique and requests about the design are collected as **Figma comments** directly on the element. The agent reads them in a review round (CLI, skill `dops-review`), sorts them, implements them, documents them in the repo and replies in the comment thread.

## How to comment
1. **Pin to the element**, not loose on the page – the agent recognises screen and component from the anchor.
2. **One topic per comment.** Two concerns = two comments.
3. **Prefix with a colon at the start** (no brackets, upper or lower case), then observation + request, ideally with a reason.
4. **`!` before the colon** marks a blocker: must be done before the design freeze, e.g. `D!: …`
5. **Discuss in the thread:** replies under a comment belong to the same item.

Each comment is referred to by **Figma's comment number** (e.g. `#17`) – in the triage, the review log and the replies.

## Prefixes

<!-- identifier: keep in English when translating – the prefix codes are letters, not words; translate only the explanations -->

| Prefix | Meaning | Example | What the agent does | Documented in |
|---|---|---|---|---|
| `D:` | **Design** – layout, spacing, hierarchy, component, token | `D: Centre the title in the mobile header` | implements clear cases directly | Figma; for tokens/components also `docs/DESIGN.md` |
| `C:` | **Content** – microcopy, labels, sample data, images | `C: "Submit" → "Send request"` | implements clear cases directly | Figma + `docs/05-content.md` |
| `L:` | **Logic** – flow, state, rule, acceptance criterion | `L: What happens if the deputy is absent too?` | presents a proposal in the triage | story file (`docs/stories/`), possibly `docs/03-flows.md` |
| `E:` | **Decision** – new or overturned fundamental decision (E from German *Entscheidung*) | `E: Allow partial approval of single items after all` | presents options in the triage | new DDR, or old DDR → `supersedes` |
| `?:` | **Question / discussion** – discuss first, do not implement | `?: Do we need the budget display on mobile too?` | replies with an assessment, implements nothing | review log; once resolved → matching prefix |
| `M:` | **Manually changed** – you changed it yourself (or with Figma AI) | `M: Item list spacing 16 → 24 because too cramped` | adopts the change, does not overwrite it, updates the docs | depending on type, like `D:`/`C:`/`L:` |

Further types: `B:` **bug** (functional defect, mostly in code) · `A:` **accessibility** · `I:` **idea** for later.
**Words work too** (shared comment schema `pinpoint/1`): `design:`, `ux:`, `content:`, `text:`, `logic:`, `decision:`, `question:`, `bug:`, `a11y:`, `idea:`, `manual:` – and German `inhalt:`, `logik:`, `entscheidung:`, `frage:`, `fehler:`, `idee:`, `manuell:`. The older bracket notation (`[D]`, `[D!]`) is still recognised.

### Coded designs (browser)
For designs in code (HTML key screens, prototypes, apps) you comment in the browser with **pinpoint**: `pinpoint serve --target <dev-port>` or `pinpoint serve --dir <folder>`, open the shown address, **Alt+C** (or 💬) → click the element → type (prefixes as above, or pick the type) → ⌘/Ctrl+Enter. Comments land in `reviews/pinpoint.json`. The agent replies in the thread and sets **"Implemented – please check"**; you check and click **✓ Resolve** – only you resolve.

### System findings: `[AI-…]`
The critique round (`dops-critique`) posts findings that need **your decision** as comments with the prefix `[AI-D]`, `[AI-C]`, `[AI-L]`, `[AI-E]` (blockers e.g. `[AI-L!]`) – with finding ID (e.g. `R1-012`), proposal A/B and reference (rubric, DDR, story). Because the comments are created through your access, they appear under your name – the prefix `AI-` in square brackets distinguishes them from your own.
**You reply in the thread:** "A", "B", "no, because …" or your own solution. Unanswered AI comments are presented in the triage.
All other findings are in the report `reviews/R<n>-findings.md`.

**Rule of thumb:** if you *want* something → `D:` `C:` `L:` `E:`. If you *ask* something → `?:`. If you *did* something → `M:` with "because …".

## Course of a review round
1. You comment (as long and as much as you like).
2. Critique session (`dops-critique`, read-only) checks the design against rubrics and docs → report + `[AI-…]` comments. You reply in the threads.
2a. Implementation session (`dops-review`) fetches all open comments + screenshots of the affected frames.
3. **Triage table:** comment → classification → proposal → affected documents. `?:` first. If several decisions are open, the agent asks them as an interactive questionnaire.
4. You confirm the batch (or correct single rows).
5. Implementation in Figma + repo, drift check Figma variables ↔ `docs/tokens.json`.
6. The agent replies to each comment:
   - `✓ done – DDR-015 · US-02.3`
   - `↷ deferred – reason … (review log R1)`
   - `✗ not done – reason …`
7. Review log `reviews/R<n>.md`, `STATUS.md`, commit.
8. **You resolve** in Figma – the API can only create and reply to comments, not resolve them. Leave a thread open if you disagree with the reply.

## What does not belong in Figma
- **Process feedback** (how we work, skills, handoffs) → design-ops feedback inbox (`dops-feedback "…"` or `feedback/inbox.md`).
- **Personal notes** that should not be implemented → not as a comment.

## Before delivery
- All comments resolved; review logs are in the repo.
- Remove the page "Review – Guide" and working pages from the shared view, or move them to the end.
