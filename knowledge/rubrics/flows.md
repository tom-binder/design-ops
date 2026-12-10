# Rubric: Flows and processes (walkthrough per persona and task)

> Checks processes across several screens – not the individual screen. Complements `heuristics.md` (H3, H5, H9 at screen level) and `b2b-patterns.md`.
> Finding ID prefix: `F`. Method: **Cognitive Walkthrough** (Wharton, Rieman, Lewis, Polson 1994) with the project's personas and flows, extended by error and abort paths.
> Sources: Wharton et al. *The Cognitive Walkthrough Method* (1994); Nielsen *Error Message Guidelines*; ISO 9241-110:2020 (robustness against user errors, own wording).

| ID | Criterion | Guiding question |
|---|---|---|
| F1 | Entry and goal | Does the persona find the entry point and recognise when they are done? |
| F2 | Number of steps and detours | Are there steps that contribute nothing to the task? |
| F3 | Redundancy | Is the same information shown several times or requested several times? |
| F4 | Transitions | After each step, does the person know where they are and what happens next? |
| F5 | Error tolerance | What happens on wrong input, abort, going back, timeout? |
| F6 | Resumption | Can the person interrupt and continue later without loss? |
| F7 | Dead ends | Does a path end without a next action (empty, rejected, no permissions)? |
| F8 | Role changes and handovers | At handovers between people, is it clear whose turn it is and who is informed? |
| F9 | Pain points | Where do waiting time, uncertainty, extra work or media breaks arise? |
| F10 | Simplicity | Is the standard case the shortest path; special cases optional instead of in the way? |

## Procedure (per flow from `docs/03-flows.md`)
1. **Define task and persona** (from `docs/01-personas.md`, e.g. "Lisa submits a mixed request"). Start state, goal, success criterion.
2. **Build a step list** from the screens/states: screen · action · expected feedback. A state missing for a necessary step → finding (K1/F4).
3. **The four walkthrough questions per step:**
   1. Will the persona try to do the right thing at this point (do they understand the goal of the step)?
   2. Do they see that the correct action is available?
   3. Do they connect the action with their goal (label, location, icon)?
   4. After the action, do they recognise that they are making progress?
4. **Play through error and abort paths** per flow: required field empty, wrong category, cancel in drawer, back navigation, rejection, query, delegation, no permissions.
5. **Count:** steps to the goal, changes between screens, fields/decisions, repetitions of the same information.
6. **Result per flow:** table step · screen · question 1–4 (✓/✗) · error path · finding ID.

## F1 – Entry and goal
- Is the entry point where the persona looks for it (navigation, notification, start page)?
- Is there a clear completion (confirmation with number, next step, way back)?

## F2 – Number of steps and detours
- Can the standard case be completed without optional steps?
- Is data the system knows prefilled (cost centre, location, supplier)?
- Does the person have to open a screen just to fetch information that could have been shown earlier?

## F3 – Redundancy
- Is the same information on a screen twice (e.g. header and card) without a different function?
- Do areas overlap in content (approval path vs. history, status badge vs. status sentence)? Each area needs its own question that it answers.
- Is an input requested twice (e.g. justification in the form and in the cart)?

## F4 – Transitions
- After every action: visible feedback, new status, whose turn is it now?
- Is the context preserved during the transition (drawer instead of page change, return to the same position in the list)?

## F5 – Error tolerance
- Are errors explained at the field, with a solution, without data loss?
- Are consequential actions confirmed or reversible (undo, withdraw, draft)?
- Does the design prevent errors in advance (prefilling, selection instead of free text, plausibility)?

## F6 – Resumption
- Are there drafts, saved filters/views, "recently edited"?
- Does the person find an open case again via list/notification?

## F7 – Dead ends
- Does every final and empty state have a next action (request again, reset filter, contact)?
- If permissions are missing, is it explained who can help?

## F8 – Handovers
- On every status change, is it visible who is notified and whose turn it is?
- Is there no gap between two roles (approval granted → who orders?)?

## F9 – Pain points
- Waiting times with an expectation (how long does it typically take)?
- Media breaks (email, PDF, other system) deliberate and with a way back?
- Points where the persona is unsure whether their action has an effect?

## F10 – Simplicity
- Is the most frequent case the most visible and shortest?
- Are special cases (delegation, request review, alternative) reachable but not in the way?
- Can an element be omitted without making a task harder (reduction)?

## Metrics (for report)
Per flow: steps to goal (standard case) · screen changes · inputs/decisions · error paths checked x/y · dead ends · redundancies.
