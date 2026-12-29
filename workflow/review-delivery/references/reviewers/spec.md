# Spec review

Read this entire guide before inspecting the change. Follow the [complete-read rule](../report.md#complete-read-rule). Ask: does the delivered change produce each promised outcome, and only the permitted effects? Do not invent or approve requirements. A passing test that asserts a different outcome cannot settle that question.

## Agreement and scope

Identify the approved spec or brief, revisions, acceptance IDs, exclusions, decisions and permitted effects. If the brief has no IDs, use short references to its observable outcomes. Distinguish confirmed behavior from proposals. Missing material intent is a decision gap, not an invitation to guess.

## Behavior and integration

Trace each in-scope outcome from its starting conditions through the actual implementation to the user-visible result or other observable effect. Include failure paths, recovery, relevant regressions and interactions across components or tickets. Check that the integrated result meets the overall agreement, not merely that individual tasks passed.

## Evidence and limits

For each outcome compare the expected result with source, test assertions and available observations at the pinned revision. Identify what was executed and what rests on static reasoning. Report coverage gaps, stale evidence and unsupported claims. Credit one check across multiple criteria only where its assertions establish each outcome. Name any missing observable result rather than requiring one test per criterion. A test total or an author's summary cannot establish that a specific outcome works.

## Scope and promises

Compare the cumulative change, including repairs and documentation, with the original scope and explicitly approved revisions. Identify missing behavior, scope expansion, conflicting promises and incorrect interpretations. Do not treat approved exclusions as defects. Account for each section and return a disposition per outcome with evidence or the precise gap. Use the shared [finding format](../report.md#findings).
