# Rubric: Business application patterns

> Check questions for internal business and process applications (procurement, approvals, administration, back office).
> Based on established enterprise design systems (SAP Fiori, Microsoft Fluent 2, IBM Carbon, Atlassian) and NN/g research on data tables and complex applications – own synthesis.
> Finding ID prefix: `B`.

## B1 – Roles & permissions
- Does each role see **only** what it is allowed to – also in lists, search results, counters, notifications (no data leak via badges/counts)?
- Are missing permissions explained instead of silently hiding elements where the person would expect them?
- Do roles change the **focus and the actions**, not the structure of the same object?
- Is it visible **why** a person sees something / has to decide (responsibility, delegation, rule)?

## B2 – Status & workflow
- Is there a consistent status model with text + icon + colour, identical in list and detail?
- Is it clear for every status: whose turn it is, what the next step is, whether there is an expectation (time)?
- Are final and exception states (rejected, cancelled, query, partial) designed?
- For multi-stage processes: is the progress (stage n of m, parallel/sequential) unambiguous?

## B3 – Data tables
- Is the table pre-sorted/pre-filtered for the main task?
- Are columns ordered by decision relevance; IDs/amounts right-aligned with tabular figures?
- Are there density options, column headers with sort indicator, a fixed header for long lists?
- Are row actions discoverable without overloading the table (hover/focus, overflow menu with text)?
- Are empty, filtered-empty and error states distinguishable ("No results for filter X – reset filter")?
- Is it recognisable how many entries there are and how many are shown?

## B4 – Filters, search, views
- Are active filters visible at all times and individually removable (chips)?
- Are there saved views for recurring work lists?
- Does search tolerate typos/synonyms; are results grouped by type?
- Is there exactly **one** search per context (no competing search fields)?

## B5 – Bulk actions
- Is multi-select clear (checkbox, number selected, "Select all" incl. page logic)?
- Does the bulk action bar appear contextually and not obscure content/focus?
- Are results of bulk actions summarised (x succeeded, y failed – why)?

## B6 – Forms & data entry
- Are fields reduced to what is necessary and intelligently prefilled (cost centre, location, person)?
- Does the form adapt to the context (category → required fields) instead of showing everything?
- Are required/optional marked consistently; validation inline and timely?
- Are there drafts/intermediate saving for longer entries?
- Are consequences shown before submitting (costs, approval path, recipients)?

## B7 – Detail view & object page
- Does the header answer within 3 seconds: what, status, whose turn, next action?
- Is the primary action role- and status-dependent and unique?
- Is the history/audit trail complete (who, what, when, why) and filterable, without crowding out the main task?
- Progressive disclosure: summary at the top, details on demand?

## B8 – Decisions & approvals
- Is the entire decision context in one place (amount, purpose, budget, justification, alternatives, rule)?
- Besides yes/no, are there constructive options (query, alternative, statement)?
- Do negative decisions require a justification that is shown to the affected person?
- On mobile, is a decision possible without scrolling past the core information?

## B9 – Notifications & communication
- Does every notification lead directly to the object and the due action via deep link?
- Does communication stay on the object (history), not in email/phone?
- Is it distinguishable: information vs. action required?

## B10 – Efficiency for frequent users
- Keyboard shortcuts for core actions, focus handling in lists (↑↓, Enter)?
- Repeat/templates for recurring processes?
- Minimal context switches: editing in drawer/split view instead of page change?

## B11 – Scaling & configuration
- Does the interface work with little and with very much data (1 vs. 500 entries, 1 vs. 6 approval stages)?
- Do UI elements disappear cleanly when a rule/function is disabled?
- Do layouts withstand long German terms, long names, large amounts?
