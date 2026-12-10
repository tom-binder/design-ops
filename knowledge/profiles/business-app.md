---
profile: business-app
status: "Draft – to be reviewed by the designer (P23–P29 from RETRO-001)"
source: "project A (DDR-001 … DDR-029, R1–R13)"
---
# Profile: business app

> **When:** internal line-of-business and process applications, back office, B2B SaaS work surfaces, admin tools – recurring use, data density, permissions, status, workflows.
> **Stance:** calm, precision, efficiency. Expression is subordinate to the task.
> Applies **in addition** to `house/principles.md` (core) and `profiles/business-app-anti-patterns.md`. Associated rubric: `rubrics/b2b-patterns.md`.

## Structure & logic

**P1 – Rules instead of case-by-case bureaucracy.** Control comes from configurable rules, not from manually checking every transaction. Where no control is needed, friction is deliberately removed. *(DDR-002 R1)*

**P2 – Rules explain themselves.** Where a rule takes effect, the UI says *why* – calmly, at the moment it takes effect, not as a warning wall. *(DDR-002, DDR-006)*

**P4 – Roles change focus, not structure.** An object has one structure; roles determine emphasis, actions and level of detail. *(DDR-001, SC-07)*

**P5 – Complexity through configuration.** One interface for small and large organisations; inactive rules create no UI elements. *(DDR-006)*

**P7 – Constructive options before the no.** Decision-makers get alternatives to yes/no: ask back, propose an alternative, request a statement. *(DDR-007)*

## Status & transparency

**P9 – Whose turn is it, what comes next?** Every status answers this in everyday language; "With" (assigned to) is a consistent concept throughout. *(DDR-014)*

**P10 – Status is objective, need for action is personal.** Badge colour is role-independent; one's own need for action gets its own marker. *(DDR-010)*

**P11 – Green means done.** Success colour only once the result is actually there for the person; red only for real rejection/errors. *(DDR-010)*

**P12 – The system is the place of truth.** Decision-relevant communication happens on the object; external channels only notify. *(DDR-005)*

## Visual stance

**P13 – Calm before effect.** One accent, colour only with meaning, no decoration in work surfaces. *(DDR-008, DESIGN.md Do's & Don'ts)*

**P14 – Density by context, not by font size.** Occasional use comfortable, frequent use compact – density via height and spacing. *(DDR-012)*

**P15 – Numbers are data.** Amounts, quantities, dates, IDs with tabular figures, right-aligned, locale format. *(DDR-011)*

**P16 – Brand must not damage semantics.** Customer colours replace the action colour only if contrast and distance to status colours are ensured. *(DDR-008)*

## Design line (from RETRO-001)

> **[Candidate]** = not yet evidenced in ≥ 2 projects (rule budget, FB-006.4): is checked, but findings are reported separately and at most with severity 2; `dops-retro` promotes or deletes.


**P23 – People are user tags.** [Candidate] Wherever a person is named (approval path, history, detail header, lists), they appear as avatar + name in bold – never as text only. *(DDR-026)*

**P24 – Status messages are boxes.** [Candidate] A statement about the state ("Where does this stand?") takes the form of a message, top-aligned with the content next to it – not a text line in the header. *(DDR-026)*

**P25 – Need for action stands out.** [Candidate] Whatever is waiting for the person gets light petrol + 3 px line + marker – the same in lists, overview and detail. *(DDR-025)*

**P26 – One primary action per area, secondary with a border.** [Candidate] Secondary buttons have a border and centred text; footer buttons standing side by side are equally wide.

**P27 – Chips name their value.** [Candidate] Filter chips show the set value ("Cost centre: All"), not just the category.

**P28 – Read first, then create new.** [Candidate] The way out "request something new" is at the end of a list, not before it – users first see what exists.

**P29 – Details on demand.** [Candidate] Lists show the essentials (title, date, amount, status, assignees); line items and history expand or are in the detail view. *(DDR-022, DDR-025)*
