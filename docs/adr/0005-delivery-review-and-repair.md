# ADR 0005: Centralize independent review and use progress-based repairs

**Status:** Accepted. The maintainer approved the review workflow, the move from a fixed repair count to progress and scope checks, and recording this decision. This supersedes [ADR 0003](0003-session-oriented-project-agreement.md#preserved-guarantees-and-integration-boundary) only for the required review perspectives and default automatic repair ceiling.

## Context

The [original repair rule](../design/delivery-workflow.md#repair-episodes) allowed one correction and one follow-up to prevent unproductive loops. It limited automatic repairs, not independent reviews. Counting attempts can stop a useful correction after new evidence emerges, yet allow a second attempt that repeats a mistake. Small, individually plausible edits can also move the work far from the original request.

Naming the reviewers in each caller made a change to the review process depend on coordinated edits across independently installed skills. Callers need to know whether the review covers the current change and what remains unresolved, not how many reviewers to launch.

## Decision

[Review Delivery](../../workflow/review-delivery/SKILL.md) owns the required perspectives, independent assignments, snapshot checks, finding consolidation, verdict and re-review plan. Standards checks engineering quality and project rules. Spec checks agreed behavior. Security checks documented security and privacy obligations against existing evidence. The authorized root retains launch and lifecycle control. The delivery lead owns corrections and the acceptance recommendation.

Return one verdict with the original reports. Missing or stale coverage blocks clearance; a complete review with material defects requires changes. A clear review does not itself accept delivery. Request another review whenever there is a concrete need, even if corrective writes have stopped.

[Work On's completion procedure](../../workflow/work-on/references/completion.md#2-perform-bounded-repairs-and-inspect-results) applies to both single changes and integrated specifications. Neither reviews nor automatic repairs have a default round limit. Continue repairs only while evidence shows progress within the original agreement. Check the cumulative change and the proposed correction against that agreement before each attempt and inspect the result before integration. Stop for material drift or any out-of-scope effect, stalled progress, recurring regressions, unresolved consequential decisions or missing authority or capability. Preserve the work and explain the smallest next decision. A finding does not authorize broader work.

## Consequences

Attempt history, the original baseline and any explicit limits survive handoffs, integration and resume. Finite worker assignments, independent evidence, project restrictions and spending limits still apply. A target that restricts reviewer assignments or caps repairs needs explicit reconciliation before those restrictions can change. Incompatible companions or insufficient permissions block the affected route; they do not justify skipping a required review.

This decision does not change installed copies, delegate additional work, select a model or authorize publication or merge. Earlier design records and trial results describe the procedures in use at the time.
