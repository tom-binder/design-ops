# Rubric: State coverage (state catalogue)

> Occasion: RETRO-001 – 14 % of the designer's comments concerned missing states (dropdown open, upload, many results, start state, longer texts, pagination, overview).
> Applies in **phase 3** (stories: `## Screens & States`) and **phase 6** (build) as a checklist, in **phase 7** as a check. Finding ID prefix: `Z`.
> Rule: Every applicable state is **designed** or **deliberately excluded** (with justification in the story). "Not considered" does not exist.

## Catalogue per screen type

| ID | State | Applies to | Question |
|---|---|---|---|
| Z1 | **Start state** (no input/selection yet) | search, catalogue, forms, filters | What do you see before you do anything? Is there an entry point without a search term (navigation, categories)? |
| Z2 | **Empty** (no data) | lists, tables, history | Action-guiding instead of "No data"? |
| Z3 | **No results** (filter/search) | search, filtered lists | How do you move on (reset filter, way out)? |
| Z4 | **Many entries** | lists, tables, result lists | Pagination or scrolling? Where are actions at the end of the list? Fixed header/footer rows? |
| Z5 | **Long content** | titles, names, free text, amounts | Wrapping, truncation with access to the full text, "Show more"? Longest realistic values tested? |
| Z6 | **Open selection** | dropdown, menu, date picker, combobox | Shown expanded with real options? Handling of "not in the list"? |
| Z7 | **Upload / attachment** | file, link, quote fields | Empty · drag hover · loading · filled (link vs. file) · error? |
| Z8 | **Validation & errors** | forms, submitting | Inline error, summary notice, system error? |
| Z9 | **Loading** | lists, detail, submitting | Skeleton/spinner, locked action? |
| Z10 | **Confirmation & undo** | consequential actions | Confirmation dialog or undo, result feedback? |
| Z11 | **Role variants** | shared screens | Each role shown with its own focus? |
| Z12 | **Interaction states** | all controls | Hover · focus · active · disabled · selected as variants of the component? |
| Z13 | **Entry / overview** | app as a whole | Is the start page ("Overview") defined? |
| Z14 | **Expanded / collapsed** | accordions, navigation, drawer | Both states and the toggle designed? |

## Check
- One row per screen: applicable Z IDs → designed (variant) / excluded (justification) / **missing**.
- Missing state with user impact = finding of severity 2, in the core flow severity 3.
