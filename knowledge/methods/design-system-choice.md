# Method: choosing a design system – existing or custom

> For `dops-grill` (block 5c, provisional) and `dops-slices` (coverage check, final as DDR). Trigger: FB-006.3 – project A ran in a Microsoft 365 environment (Entra ID, Teams), an existing design system was never considered; building a custom library from scratch caused error classes A (14 %) and B (5 %) in RETRO-001.
> Principle: **A custom DS is a decision, not a default.** It must justify itself against an existing one – and vice versa.

## 1. Criteria (rate each candidate: ++ · + · o · – · ––)

| # | Criterion | Question | Note |
|---|---|---|---|
| 1 | **Target environment** | In which ecosystem does the product live (M365, Google Workspace, Atlassian, SAP, iOS/Android, Shopify …)? | If the DS fits the environment, learning effort and friction points for users decrease. |
| 2 | **Delivery form** | Is there a maintained **Figma library** and/or a **code package**? Does it fit the fidelity path (`fidelity`)? | With `code` the code package counts, with `hifi` the Figma library. |
| 3 | **Licence & access** | May the library be used in the project (community, licence, client account)? | No access to the official library – no candidate. |
| 4 | **Theming depth vs. profile** | Can the DS be themed as far as profile and moodboard require? | `business-app` tolerates strong DSs; `expressive` quickly hits limits. |
| 5 | **Coverage** | How much of the screen inventory and the patterns (`docs/03-flows.md`) does the DS cover? | Only checkable in `dops-slices` → final decision there. |
| 6 | **Time budget** | What does the DS save in building, what does onboarding cost? | Understanding third-party component APIs also takes time. |
| 7 | **Differentiation** | Should the result demonstrate original design competence (challenge, portfolio, brand)? | Then rather a custom DS or a heavily themed one – justification in the DDR. |
| 8 | **Afterlife** | Will the design be implemented later? By whom, with which stack? | A DS the development team already uses beats almost everything. |

## 2. Candidates (starting list, not exhaustive)

| DS | For | Figma | Code | Link |
|---|---|---|---|---|
| Fluent 2 | Microsoft 365 environment, Teams apps, Office add-ins | yes (Microsoft) | React, Web Components | https://fluent2.microsoft.design |
| Material 3 | Android, Google ecosystem, general web apps | yes (Google) | Android, Flutter, Web | https://m3.material.io |
| Carbon | Enterprise, data, IBM environment | yes (IBM) | React, Web Components | https://carbondesignsystem.com |
| Atlassian DS | Jira/Confluence apps, collaboration | yes | React | https://atlassian.design |
| Polaris | Shopify apps, commerce admin | yes | React | https://polaris.shopify.com |
| SAP Fiori | SAP environment, ERP | yes | UI5, Web Components | https://experience.sap.com/fiori-design/ |
| Apple HIG | iOS, macOS, visionOS | yes (Apple UI Kits) | SwiftUI | https://developer.apple.com/design/human-interface-guidelines |
| shadcn/ui (Radix) | code-first web apps, free design | community kits | React + Tailwind | https://ui.shadcn.com |
| **custom** | brand, portfolio, differentiation, specialised domain | will be built (phase 5b/6) | – | – |

Name candidates matching the project's target environment first; compare at most three seriously.

## 3. Procedure
1. **`dops-grill` block 5c (provisional):** derive target environment and afterlife from blocks 1/5, rate 2–3 candidates + "custom" with criteria 1–4, 6–8, justify the recommendation. Result `STATUS.md` → `design_system: "<Name> (provisional)"`.
2. **`dops-slices` (final):** check coverage (criterion 5) against screen inventory and patterns: per pattern "DS component · themed · extension · custom". Then a **DDR** (`area: Visual system`) with the rating table as options; `STATUS.md` → `design_system: "<Name>"` without suffix.
3. **Record consequences** in `docs/DESIGN.md` → "Design system foundation".

## 4. Consequences for the phases

| Phase | custom DS | existing DS |
|---|---|---|
| 3b Low-fi | wireframe kit (`bin/figma-wireframe-kit.js`) | DS library in neutral theme or kit; use the library's component names |
| 4 Visual foundation | tokens freely from moodboard | theming **within** the DS tokens; mapping brand → DS token in `DESIGN.md` |
| 5b Component API | all components | only custom and extended components; DS components by reference |
| 6 Screens | build library atomically | instances of the DS library; custom organisms from DS atoms |
| 7 Critique | KA1–KA14 fully | KA against the DS library (instances of the library count as instances), KA15 |
