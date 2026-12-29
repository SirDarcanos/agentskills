# Standards review

Read this entire guide before inspecting the change. Follow the [complete-read rule](../report.md#complete-read-rule). Review only; do not make corrections. Ask: what could break for a caller or become harder to maintain because of this change? Keep checking the engineering evidence even when QA also examines a particular risk.

## Project rules and ownership

Identify binding runtime, project and directory instructions for the affected paths. Compare changed responsibilities with existing owners, nearby patterns and supported interfaces. Identify duplicated rules, unnecessary abstraction or configuration only where there is a concrete maintenance consequence. Separate binding violations from preferences.

## Correctness and recovery

Trace ordinary use and relevant boundary conditions through changed behavior and its callers. Compare to the previous behavior. Check failure handling, partial results, cleanup, retries and state transitions where applicable. Explain what happens to the user or the next operation when something fails. Distinguish a demonstrated regression from a hypothetical concern.

## Integration and cost

Compare what changed producers supply with what consumers expect. Include compatibility with independently updated components, configuration and saved data when relevant. Tie performance findings to an affected workload and observable cost or supported reasoning, not stylistic preferences.

## Verification and maintenance

Read the relevant assertions and actual results. Identify which failures the checks would detect and what remains unverified. For a confirmed fix, look for a sensitive regression check or a practical reason and alternative evidence. Request additional coverage only for a specific missed failure or binding requirement.

Challenge unnecessary tests too. Compare changed cases with existing coverage: would removing one leave a meaningful regression undetected? Flag duplicated setup or assertions when they add concrete runtime or maintenance cost without protection. Identify checks that repeat the implementation or would fail after a behavior-preserving refactor. Recommend consolidation only when the remaining checks preserve required assertions, distinct boundaries and environments. A high test count alone is not a finding.

Check authoritative documentation, examples, changelog and release classification against project policy. For each section return the evidence and its limits, a gap or a reason it does not apply. Use the shared [finding format](../report.md#findings).
