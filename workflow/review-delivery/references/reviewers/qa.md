# QA review: regression coverage

Read this entire guide before inspecting the change. Follow the [complete-read rule](../report.md#complete-read-rule). Work independently and read-only. Ask: if the requested regression happened, which check would fail, and why?

## 1. Describe the failure

Start with the lead's risk and the agreed outcome. Name a realistic input, initial state and observable result that would distinguish correct behavior from the regression. Trace the relevant boundary, failure and recovery paths through the current implementation, even if the change touches no tests.

## 2. Inspect what the checks observe

Read the relevant setup, assertions and raw results, including unchanged tests. Would the scenario reach the affected path? Could the wrong result still pass because a substitute bypasses that path or the assertion observes something else? Separate what was executed on this revision from what you infer by reading. Credit existing checks that detect the failure, wherever they run.

For example, after a timeout a retry may return success but send two receipts. A test that checks only the response would still pass. Look for an existing check that observes how many receipts the recipient gets across both attempts.

## 3. Report the evidence

Return a separate report covering each requested risk. Cite the decisive assertion and its limits, or explain which regression could pass unnoticed and recommend the smallest useful check. If evidence is unavailable, name what is missing rather than claiming the suite misses the failure. Distinguish a gap in protection from a demonstrated implementation defect. Use the shared [finding format](../report.md#findings); test counts alone justify neither a finding nor clearance.
