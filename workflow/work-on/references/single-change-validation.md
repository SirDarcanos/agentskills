# Single-change validation

Read when changing or exercising the single-change entry, method composition or shared ledger. [Entry checks](validation.md#reproducible-static-checks) still apply. This package contains instructions, not an executable delivery controller.

## Offline fixtures

With Python 3.9+ and Git, from this package directory:

```sh
python3 -B scripts/check-single-change-fixture.py
```

The same command works from an independently copied package. The script creates temporary local Git fixtures with a synthetic commit identity, runs bounded subprocesses and removes only its own temporary directory. Git-control environment variables are stripped, global/system configuration is isolated, and hooks/templates are disabled. A separate sacrificial sandbox verifies hostile repository/worktree/index/template/config overrides cannot escape the fixture. No remote tracker/PR, installed discovery, delegation, services or model calls occur. Do not run it against a user's project.

| Fixture | Executed scope and failure protected |
| --- | --- |
| Direct change | Local branch, existing baseline, meaningful whitespace regression red, implementation green, protected staged/unstaged/untracked/link state unchanged |
| Conversation diagnosis, no ticket | Retained synthetic cause/reproduction/source identity consumed directly without a ticket ID, tracker or second diagnostic run |
| Stale evidence | Deciding source digest drifts; actual check rejects the new bad state, dependent check refreshed while unaffected evidence remains current |
| Method composition | Baseline protection then test-first increment; baseline artifact preserved and one ledger/history retained |
| Missing optional model | Explicit none/absent endpoint fixture performs ordinary implementation/checks with zero attempted model requests |
| Material-check blocker | Focused pass plus truly absent required integration check; observed process failure remains unavailable, no install or repair retry |
| Git environment isolation | Hostile Git variables target a separate sacrificial repository/index and hook templates; fixture init/add/commit remain local, external bytes/modes/HEAD stay unchanged and no hook marker appears |
| Static guard assertions | Metadata/body handoff gates, no routine method questionnaire/self-review substitution/nested pools, retained shared repair/model history and inactive dispatch boundary |
| Portable authority/source-target guards | Conditional coordination retains bounded review authority; tracked sources, not local policy or installed copies, receive reusable fixes |
| Delivery → feedback → selected PR | Actual source/check drift and protected state; zero ordinary PR effects, then one explicitly selected fake-host draft/read-back with missing review visible. Not live publication or independent review. |
| Missing review | Actual absent axis files and local pass; fixture oracle keeps acceptance blocked and report separate |
| Project/stage/compatibility guards | Existing-guidance reuse, conditional reads, affected-only reopening and retained legacy anchors; static assertions, not agent adherence |

The caller steps and ledger objects in these fixtures are synthetic test oracles, not runtime enforcement. They demonstrate executable checks, dirty-work preservation, drift and the modeled handoffs. Static text assertions guard accidental deletion of instructions; they do not prove an agent follows them. These fixtures neither independently review the formatter nor accept its delivery. Full autonomous composed agent/installed-runtime and live tracker/PR/model paths remain unexecuted by this script.

## Required-review authority cases

Read [required-review authority](coordination.md#required-review-authority) and the discovered Review Delivery handoff when exercising these cases. Use independently copied packages and a synthetic target with no local standing-permission policy. The table specifies expected decisions, not executed agent behavior; source guards check instruction presence only.

| Case | Required observation |
| --- | --- |
| Explicit Work On delivery, no local permission policy | The root may launch Standards, Spec and Security without another prompt. No QA assignment without a lead request. |
| Older delivery resumed after a package update | Apply the original grant. If it covers only Standards and Spec, check for separate authority for Security and requested QA. Block clearance for uncovered required reviews. |
| Work On Spec delivery / assigned ticket | Same authority is inherited from the overall request; ticket lead asks the existing root to launch reviews, never a nested pool. |
| Lead requests QA for a specific regression | The current delivery grant covers QA and necessary re-review for that risk. Pass the scope and risk through the root. A companion that ignores the request cannot clear the change, even after resume. A project prohibition blocks launch and clearance. |
| Explicit user/project/runtime prohibition | Restriction wins; no unauthorized reviewer launches, and independent acceptance remains blocked. |
| Corrective writes paused / new evidence gap | Ask for another review regardless of prior count. Do not start another automatic repair or reset history. |
| One slot / missing bounded runtime | Sequence axes with one available slot; genuinely missing capability preserves implemented-but-unaccepted work, not a fictitious permission gap. |
| New disclosure/spending or optional worker/assessment | Required review grants none of those extra effects; obtain their separate approval or report the affected blocker. |
| Library read or investigation-only request | No delivery execution authority is originated; standalone review must establish its own permission. |
| Reusable-skill correction | Actual diff changes tracked skill behavior; local policy alone cannot satisfy acceptance and installed copies remain protected. |

When running an agent exercise, record actual launches, prompts, protected manifests, reviewer outputs and limitations separately from this authored matrix. No live tracker mutation, service call or installation is needed to inspect these instructions.

For agent exercises, additionally record actual invocation/approval, runtime, companion source identities, tools/effects, protected manifests, root ledger/repair counts, local versus integrated snapshots, independent axis reports and all failed/stale/not-run checks. A hand-authored scenario is not an executed agent trial.

## Evidence retention

Retain per-change results in conversation or a user-selected approved destination. No routine durable report/handoff is required; active ownership, uncertain effects and spent allowances remain safety obligations. The runnable script and this reference are reusable validation, not a source-checkout prerequisite.

Walk the complete written procedure from independently copied packages without this collection's Git metadata, issues or design records. Exercise compatible existing guidance, missing/conflicting common policy, no optional model permission, a no-ticket diagnosis, no-PR completion, feedback and explicit PR selection. Record actual actions separately from source guards and authored expectations. Historical comparisons for source development belong outside the copied package, never as consumer requirements.
