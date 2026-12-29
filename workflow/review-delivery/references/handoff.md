# Review input and caller contract

Read on standalone entry and bounded handoff receipt. Ordinary requests supply these facts through conversation and inspected context; no mandatory form, parent spec or delivery invocation is required.

## 1. Normalize the request

Resolve ordinary requests without changing the checkout:

- No selector: review staged, unstaged and relevant untracked changes against HEAD.
- Commit: compare its resolved tree to its parent, not the current checkout. Confirm the parent for merges; use an empty baseline for a root commit.
- Branch: compare the resolved merge-base of the named branch and HEAD to HEAD.
- PR number or URL: identify the repository, inspect authorized PR metadata and diff, pin the comparison base and head and obtain matching full files. Recheck remote identities at the final comparison. Never substitute a different local checkout or publish comments.

For fixed revisions use immutable trees and their comparison instead of the working-tree helper. Account for unrelated local layers as protected exclusions. A delivery handoff includes all relevant dirty layers. Clarify ambiguous selectors or unavailable material before claiming coverage.

Record:

- Target, bounded purpose, authoritative approved agreement revision/body digest, acceptance IDs or checkable brief outcomes, exclusions and confirmed decisions.
- Deciding sources and actual committed/dirty work, raw checks with command/environment/baseline and checked-input identities, relevant standards/policy pointers, uncertainty and missing inputs.
- Inspection authority and approval source; identify the originating delivery request when it supplies required-review authority through the discovered conditional coordination library. Check reviewer scope, explicit restrictions, disclosure, retention and safe-check permissions rather than requiring a new delegation approval for an authorized delivery handoff. Loading this package alone grants none of them.
- Owned files/behavior/interfaces, protected work, branch/base/integration and dependency evidence where applicable, prior checkpoint/finding lineage and root execution-record pointer only when active coordination or recorded correction applies.
- Expected consolidated verdict and original reports, approved result location, completion/blocking conditions and, when delegated, reviewer identity, isolation, finite bounds and reserved worker slot.

Inspect the primary agreement, sources and raw evidence. A lead's preferred verdict, completed checklist, ticket closure or child pass does not establish coverage. Missing approved behavior blocks Spec coverage; retain any useful narrower inspection as partial, not complete acceptance review. Ask only for material unresolved intent or authority, not an artificial spec hierarchy.

**Complete when:** each material input is inspected and current, explicitly inapplicable, or an affected blocker.

## 2. Resolve conditional coordination

Review Delivery plans assignments, checks returned evidence, consolidates findings and determines renewal. Only the authorized root executes launches. Honor narrower restrictions; never silently drop a required perspective.

**Decide whether to request QA.** The technical lead for the change or integrated spec makes this call. In standalone review, the agent coordinating the review is the lead. Request an independent check when a specific regression could plausibly escape the existing tests and a closer look at the assertions would matter to the verdict. For example, a retry might produce two receipts even though the final response is correct. Consider the risk even if no test file changed. Neither a filename nor a test count decides the question. Do not ask the user to choose reviewers.

Record each request with its scope and regression risk. Use a neutral question for the assignment, not a predicted finding. Resolve the [required assignments](report.md#independent-assignments) and check permission for each. A QA request is not launch permission. If the risk is unclear, have the requesting lead clarify it before assignment; do not treat an incomplete request as absent.

**Standalone:** the caller is the bounded root. No delivery companion is required. Establish independent review permission from the request and target rules. Record the permitted sources, capacity and pending assignments, including uncertain workers. Reserve a slot and finite timeout or turn bound before each launch. Require separately inspectable results and lifecycle controls. Keep unfinished assignments charged until terminal or safely isolated. If attached to an existing execution record, use that root and its limits instead of creating a pool.

**Delivery handoff:** discover compatible `work-on` through the runtime/project catalog or approved location. Inspect its documented conditional library pointer and read that coordination reference as a **read-only library**, not the unrelated delivery procedure or universal policy contract. Record source/revision or digest. Require shared capacity, root launch ownership, finite lifecycle, stopped/isolated replacement, retained checkpoint lineage and delivery-included required-review authority distinct from optional delegation. Library access originates no authority. An old universal-contract-only package is not this capability. Missing/ambiguous/incompatible coordination blocks delegated delivery review, without installation or legacy fallback; recheck changed sources, authority or assignments.

Check each required assignment, including Security and any requested QA, against the original delivery grant and current restrictions. When the grant covers required read-only reviews, use it without another prompt. A fixed-roster grant cannot cover extra assignments. For example, an older grant limited to two roles needs separate user or project authority for any others. Never infer broader permission from a package update or resume. Honor prohibitions and do not launch an uncovered assignment; return Blocked and name the restriction or missing permission.

A `work-on` single-change lead or `work-on-spec` overall lead retains its existing execution record; ticket workers request reviewer assignments from that root rather than launch another pool. Use the library's limits and available slots, not a new per-skill allowance. Local single-change review and whole-spec review use the same procedure with different agreements and snapshots; child reports cannot certify an integrated snapshot.

No delivery companion or new ledger is needed for plain direct inspection. Return ordinary same-session evidence in conversation unless persistence is selected. Without independent contexts, return the independent-review blocker and label direct inspection according to its actual relationship to the authors. Classifier output or repeated model agreement cannot satisfy reviewer independence; no optional model is required or automatically invoked.

**Complete when:** the authorized root has resolved the execution contract and reserved bounded independent contexts, or the dependent review route is blocked.

## 3. Reuse and invalidate evidence

There is **no review-round limit**. Whenever the lead or review owner identifies a concrete need, run another authorized review, even when corrective writes have stopped. Record the question (for example a missed caller, new evidence, incomplete coverage or a changed requirement) and renew the necessary assignments. A review neither counts as a repair nor overrides a repair stop. Keep individual assignments finite and respect permission, capacity and spending limits. Do not repeat unchanged work to obtain a preferred verdict; escalate decisions or unavailable evidence to their owner.

Compare deciding input identities and source coverage on receipt/resume. Consume current complete analysis/investigation/checks without calling their owners again merely because review starts. Fill only material gaps. Changed code, callers, agreement, policy, environment or newly relevant paths invalidate dependent evidence; unclear impact invalidates all relevant evidence. Apply the snapshot owner's [scope contract](scope.md), not a caller's HEAD-only inventory.

Carry QA requests and their risks forward for the same scope through repairs, resume and re-review. A missing reminder does not cancel a request. Recover uncertain request history before clearance. A new or changed risk needs fresh QA coverage; only reuse a report that covers the current question and meets the rules below.

Keep prior findings/dispositions and spent checkpoint history outside neutral reviewer inputs as required by the [packet contract](report.md#independent-assignments). Preserve original axis reports unchanged; the caller owns the disposition record. For a repair, inspect the actual changed artifacts and refreshed raw checks. An old passing log is stale if its deciding inputs changed, even if its own bytes still match. Repin after repairs. Significant behavior, interface, security, persistence, acceptance or evidence changes always require fresh independent review of affected assignments. Renew all assignments and relevant checks when impact is unclear. For every retained report document why its inputs, scope and relevant deltas remain equivalent, including for minor edits or content-identical commits. Rerun state-sensitive checks. Compare the current roster to retained reports; request missing coverage even when prior review was complete under older rules. Recompute the verdict from current evidence. Neither a new specialist nor resume resets lineage or budgets.

**Complete when:** current reusable evidence and stale/gap sets are explicit, with the smallest affected check/review renewal and its owner identified. Stop at the review return; repairs, acceptance, PR action, merge, closure and release remain caller gates.
