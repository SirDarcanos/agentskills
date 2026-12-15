# Independent review and verdict

## Independent assignments

After the [handoff checks](handoff.md), record each reviewer's identity/context, relationship to authors, access and timeout/turn bound. No reviewer receives another's conclusions before returning.

1. Supply the same approved agreement, actual source/diffs, standards and raw checks for the pinned scope. Keep progress metadata outcome-free. Exclude prior reviewer verdicts, quoted findings and the lead's preferred outcome from narratives and supporting inputs. Retain originals separately as history.
2. Give explicit file and search boundaries excluding earlier reports and retrospective commentary. A fresh context alone does not prevent exposure through broad searches. If a material source cannot be made available independently, return that blocker rather than hiding it.
3. If a reviewer sees excluded conclusions, retain its result as ineligible. Record exposure, confirm termination or isolation before replacement, correct the packet and renew affected assignments within existing capacity. An allowlist alone is not proof of isolation.

**Packet complete when:** every assignment has independently inspectable neutral evidence and explicit boundaries, or the gate is blocked. The following table defines the required roster:

| Axis | Required challenge |
| --- | --- |
| Standards | Apply actual runtime, project and directory rules. Check correctness, failure handling, regressions, integration, ownership, unnecessary complexity, duplication and demonstrable performance costs. Inspect documentation, changelog and release classification. Distinguish binding conventions from personal preferences. |
| Spec | Trace every in-scope acceptance ID or brief outcome to delivered behavior and actual evidence, including failure paths and integration risks. Inspect sources and assertions, not totals. Identify missing behavior, unsupported claims, scope creep and conflicting documentation. Distinguish approved exclusions from defects. |
| Security | Map applicable documented security, privacy and data-handling requirements to the change and existing check results. Cite each obligation and evidence of compliance, deviation or missing proof. If none apply, explain why from policy and scope. Missing material policy or evidence is a gap, not an exemption. This is a compliance review, not vulnerability discovery or active testing. |

Each reviewer reads complete changed files in scope (prior content for deletions), not just diff hunks, plus relevant unchanged callers, interfaces, tests and documentation. For non-text artifacts inspect appropriate metadata or equivalent evidence. Focus on effects introduced or exposed by the change; distinguish unrelated baseline issues from unmet binding obligations. Verify assumptions or name uncertainty instead of reporting speculation. Any reviewer may raise cross-cutting issues. Missing material input, access, coverage or checks remain explicit gaps. No findings means none in the stated inspected scope, not proof of correctness.

## Findings

For each finding provide:

- Stable ID, axis and exact file/line or artifact/criterion location at the pinned state.
- Observed behavior, triggering conditions and reproducible evidence or clearly labeled static reasoning.
- Requirement/policy source for a binding violation, or explicit **judgment call** with alternatives and consequences.
- User or operational impact. Classify **blocking**, **nonblocking** or **decision required** and explain why. A preference alone cannot block acceptance; a demonstrated material defect needs no style rule.
- Actionable correction or bounded follow-up, affected scope/checks and uncertainty.

## Consolidation and verdict

After the final freshness check, reconcile the required roster with actual reports, including any retained under the [reuse rules](handoff.md#3-reuse-and-invalidate-evidence). Check identity, independence, access, coverage and current inputs for each. Never infer completion from a report count or a previous verdict.

1. Group findings only when they demonstrate the same cause and correction on the same scope. Link every source ID, rationale, location and checkpoint to the group. Preserve distinct consequences, disagreements and original reports. Keep the strongest supported impact visible; do not settle disagreements by voting or averaging.
2. Return one verdict, applying these rules in order. List every applicable blocker even when another takes precedence:
   - **Blocked** — any missing, stale, exposed, restricted or incomplete required review, material evidence gap, unresolved material disagreement or required decision. Name the missing evidence or decision owner. Keep known defects visible.
   - **Changes required** — coverage is current and complete but a material finding remains. Identify the correction and affected checks.
   - **Clear** — all required reports are independent, complete and current, with no unresolved material finding or decision. List nonblocking findings separately. Clear concerns review only.
3. Name the affected checks and assignments to renew, the inputs that would invalidate retained evidence and the next owner. The caller returns refreshed evidence here after repair; it cannot clear a prior verdict by closing a finding itself.

## Return format

Use Markdown; no required machine schema:

```text
Verdict: Blocked / Changes required / Clear; coverage status and reasons
Agreement: revision or digest; acceptance IDs; exclusions
Snapshot: record pointer; base/HEAD or non-Git manifest; included paths/support
Independence: reviewer/context per axis; author relationship; authority and bounds
Coordination: root, capacity, lifecycle, retained checkpoints and applicable library
Freshness: initial/per-review/final comparisons; discovery and input results
Coverage per assignment: files, rules/criteria, checks, findings, gaps and justified exclusions
Consolidated findings: group, source IDs, evidence, impact, disagreement and correction
Documentation: authoritative docs/changelog/impact policy; updates or justified no-change
Artifacts: original axis report locations; changed target artifacts (none for read-only review)
Next action: decisions, affected checks and review renewal with owners
```

Keep each original axis report accessible in conversation or the user-selected approved evidence home. No routine durable report is required; retain safety accounting for active owners, uncertain operations and spent allowances. Record commands, environment/baseline, exact inspected state, outcomes and evidence pointers. Distinguish **executed**, **static**, **not-run**, **failed** and **stale**. Authored scenarios are not execution evidence.

The caller records dispositions separately: resolved with fresh evidence, accepted agreement change by its owner, deferred nonmaterial issue or unresolved blocker. Reviewers do not change acceptance, mutate trackers, repair files, merge or publish. Delivery requires the caller's other gates too.
