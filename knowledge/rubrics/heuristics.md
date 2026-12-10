# Rubric: Usability heuristics (Nielsen × ISO 9241-110)

> Merged from Jakob Nielsen's 10 usability heuristics (NN/g, 1994/2020) and the interaction principles of ISO 9241-110:2020 (own wording, no quotations from the standard).
> Per criterion: concrete check questions. Finding ID prefix: `H`.

| ID | Criterion | Nielsen | ISO 9241-110 |
|---|---|---|---|
| H1 | Visibility of system status | #1 | Self-descriptiveness |
| H2 | Users' language | #2 | Conformity with user expectations |
| H3 | Control and freedom | #3 | Controllability |
| H4 | Consistency and standards | #4 | Conformity with user expectations |
| H5 | Error prevention | #5 | Use error robustness |
| H6 | Recognition rather than recall | #6 | Self-descriptiveness |
| H7 | Flexibility and efficiency | #7 | Suitability for the user's tasks, individualisation |
| H8 | Focus and reduction | #8 | Suitability for the user's tasks |
| H9 | Recognise and recover from errors | #9 | Use error robustness |
| H10 | Help and learnability | #10 | Learnability |
| H11 | User engagement / trust | – | User engagement (new in 2020) |

## H1 – Visibility of system status
- In every state, does the person know **where** they are, **what** is happening and **what comes next**?
- Is there visible feedback after every action (confirmation, status change)?
- Are loading, empty and error states designed – not only the filled state?
- Is it recognisable **whose** turn it is and how long it will take?

## H2 – Users' language
- Are users' terms used, not system or buyer jargon?
- Do terms match the project glossary (`CONTEXT.md`) exactly?
- Do order and grouping follow the logic of the task, not the database?

## H3 – Control and freedom
- Is there a clear way out of every action (cancel, back, save draft)?
- Are consequential actions reversible or confirmed before execution?
- In drawers/dialogs, does the person stay in context and can they close without data loss?

## H4 – Consistency and standards
- Does the same concept look the same and have the same name everywhere (status, actions, amounts)?
- Are platform and industry conventions followed (tables, filters, forms)?
- Is the primary action in a consistent position and present only once per area?

## H5 – Error prevention
- Are errors prevented before they happen through prefilling, constraints and hints?
- Are consequences visible before submitting (e.g. approval path, costs)?
- Are destructive actions spatially and visually separated from frequent ones?

## H6 – Recognition rather than recall
- Does the person have to remember information from another screen to decide here?
- Is decision context (budget, justification, history) visible where the decision is made?
- Are options visible instead of hidden (no required knowledge of shortcuts for occasional users)?

## H7 – Flexibility and efficiency
- Are there accelerators for frequent users (keyboard, multi-select, saved views, templates)?
- Can occasional users cope without these accelerators?
- Is the number of steps for the most frequent task minimal?

## H8 – Focus and reduction
- Does irrelevant information compete with the core task of the screen?
- Is the visual hierarchy unambiguous (one main message, one main action)?
- Are there elements without a requirement (→ consistency rubric K2)?

## H9 – Recognise and recover from errors
- Do error messages say in plain language **what** is wrong and **how** to fix it?
- Are errors shown where they occur (inline), not only collected at the top?
- Are inputs preserved after an error?

## H10 – Help and learnability
- Can an occasional user complete the core task without training?
- Do hints explain rules at the moment they take effect ("why this approval")?
- Do empty states guide action (next sensible step)?

## H11 – Trust
- Does the system feel reliable and fair (no surprises, no distrust of users)?
- Are other people's decisions traceable (who, when, why)?
- Is red reserved for real errors/rejections?

## Sources
- Nielsen, J.: 10 Usability Heuristics for User Interface Design. https://www.nngroup.com/articles/ten-usability-heuristics/
- ISO 9241-110:2020 Ergonomics of human-system interaction – Part 110: Interaction principles. https://www.iso.org/standard/75258.html
