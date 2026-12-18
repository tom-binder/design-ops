---
name: dops-handoff
description: "Condenses the current session into a handoff document under handoffs/ so a fresh session can continue without prior knowledge, and updates STATUS.md. Use at phase end, before a context switch, when the context gets full, for \"handoff\", \"hand over\", \"Übergabe\", \"Session beenden\"."
---

# dops-handoff – hand over to the next session

Fork of the idea behind Matt Pocock's `handoff`. Difference: handoffs are **persistent and versioned** in the project repo, because they are part of the process documentation.

**Language:** resolve with `python3 "$DOPS_HOME/bin/dops-config.py" show` — chat in `chat_language`, project documents (handoff, `prompts/next.md`, STATUS) and Figma text in `docs_language`, identifiers per `$DOPS_HOME/knowledge/identifiers.md`.

## Rules
- **Fork, do not compress.** After the handoff a new session is started that points to the file.
- **Do not duplicate.** Content already in brief, CONTEXT, PRD, flows, stories, DDRs or DESIGN.md is only referenced by path.
- **Only record what would otherwise be lost:** implicit preferences, rejected options with reasons (if no DDR), the designer's moods/concerns, half-finished thoughts.
- Short: target ≤ 1 screen page.

## Procedure
1. Determine the next ID (`handoffs/H<n>-<focus-slug>.md`), template `handoffs/_template.md`.
2. If the user passes an argument: it describes the focus of the next session – tailor the handoff to it.
3. Fill the sections; name "Recommended skills" concretely.
4. Write out the **"First prompt for the next session"** – ready to copy, including the files to read.
5. **Save the same prompt as `prompts/next.md`** – `start.command` or `bin/dops-start` passes it automatically at the next start and archives it to `prompts/done/`. First line = short title (becomes the archive file name), then the prompt text without a code block. If a `prompts/next.md` already exists: show its content and ask whether to replace it.
6. Update `STATUS.md`: "Latest handoff" → new path, "Relevant artefacts" → reading list for the next session, log entry.
6a. **Record time:** ask the designer "How many minutes were you actively working in this session yourself?" (in `chat_language`; an estimate is enough, "don't know" = empty), then `python3 "$DOPS_HOME/bin/dops-time.py" stop --phase <phase> [--runde R<n>] --aktiv <min>` and `python3 "$DOPS_HOME/bin/dops-time.py" --apply` (writes "Actual h" into the phase table).
6b. **Retro notes** (FB-021) – only if this session's chat shows something worth keeping for the retro that is in no comment, DDR or review log: the designer had to correct or repeat something, a detour cost noticeable time, or a way of working clearly paid off. Append **at most 3 lines** to `reviews/retro-notes.md` (create it with the heading `# Retro notes`): `- YYYY-MM-DD · phase <id> · correction|detour|worked · <one sentence: what happened, presumed cause>` (sentence in `docs_language`). Summarise, do not quote; no personal or confidential details. **Nothing worthwhile → write nothing** and do not mention it.
7. `python3 "$DOPS_HOME/bin/check-md.py" --fix .` – must report "OK".
7a. **Save points** (README principle 13): if the session changed Figma and has not yet created a named version → the Figma MCP save-version tool (`save_file_version`: file key, title, description) ("<phase/round> · <short>", in `docs_language`). If a phase ends with the handoff → commit "Phase <n>: …" (incl. handoff), otherwise no commit.
8. Show the designer the first prompt, point to `prompts/next.md` (start by double-clicking `start.command`) and recommend ending the session.
   **Live session** (env `DOPS_LIVE` is set – the session keeps running, e.g. on a server with a comment channel, steered via Remote Control; check with `printenv DOPS_LIVE`): do **not** recommend ending it – a restart there needs a manual confirmation on the server. Recommend instead: `/clear`, then "next phase" (in `chat_language`, e.g. „nächste Phase“).
