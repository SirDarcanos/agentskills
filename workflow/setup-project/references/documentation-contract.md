# Project documentation contract

This is setup's authoring contract, not a mandatory runtime library. The target project owns its working agreement; other skills consume that guidance without loading Setup. Preserve meaningful existing homes and customizations. Compatibility depends on responsibilities and effects, not filenames, template versions or hashes.

## 1. Map the smallest useful agreement

Locate applicable entry-point, directory and organization rules. Map each responsibility below to existing authoritative guidance or a proposed section. One concise working agreement may contain context inline or link it separately; do not create a manual of every specialist procedure.

| Responsibility | Meaningful common guidance | Load only for the relevant operation |
| --- | --- | --- |
| Context and decisions | Purpose, operating constraints, who confirms intent and consequential commitments; routine technical ownership and collaboration preferences | Product sources and affected domain records |
| Requested effects | Allowed ordinary actions, restrictions, user-selected stages, branch and artifact-publication authority | Tracker destination/roles, settings and release procedures |
| Safety | Preserve unrelated files, index state, modes, links and history; truthful evidence; unknown permission remains ungranted | Exact approvals for destruction, sensitive disclosure, spending, installation, credentials, merge, deployment or release |
| Verification and review | Risk-appropriate checks; material missing/failed checks and unresolved material findings block acceptance; applicable independent review under the project's review contract; refresh affected evidence after changes | Method loops, full dirty-state review snapshots, repair progress checks and finite worker assignments |
| Documentation | Maintain confirmed authorized meanings and changed documentation/changelog in their authoritative homes; selective ADRs require explicit agreement/permission and preserved rationale/history | Actual glossary, ADR and release sources when used |
| Evidence and continuation | Same-session evidence may remain in conversation; user selects persistence; active ownership, uncertain effects and spent allowances survive interruptions | Coordination, recovery or an explicitly requested handoff |

Common guidance also tells agents to discover needed companions, inspect complete entries and relevant references, verify semantic compatibility and source identity, recover truncated reads before acting, and resolve links from their containing file. Missing/incompatible helpers block only their dependent route, without installation or silent legacy substitution. This is not a catalog requiring every companion on every invocation.

Choose verification by meaningful failure risk and existing coverage; new checks protect distinct failures, without test quotas or blanket test-first requirements. Preserve binding security/privacy/recovery checks; propose conflicting policy changes for approval instead of ignoring them.

For delivery, use progress-based repairs without a default round limit. Preserve original scope, finding history and explicit restrictions across methods, workers and resume. Stop for stalled progress or cumulative scope drift and request a decision before expanding scope. The lead chooses useful concurrency subject to actual restrictions and finite assignment bounds. Reviewers remain independent, read-only and separate from authors and each other's conclusions. Keep mechanics with their procedure owners; the common agreement need not embed their algorithms.

## 2. Establish semantic compatibility

Use guidance already available in context; read relevant authorities fully, not every optional record.

1. Compare each responsibility with the requested operation. Record **already satisfied**, **missing**, **changed decision**, **conflict** or **unverifiable**, with its actual source and behavioral consequence. Existing equivalent prose is sufficient, even if Setup never produced it.
2. Reuse compatible guidance without setup repetition or cosmetic rewriting. An unchanged agreement that already supports these defaults needs no change. Neither the lack of a dedicated collaboration section nor a different explicit collaboration preference blocks otherwise compatible work. Missing common decision/safety/verification guidance blocks the dependent project workflow; ordinary skills explain the specific prerequisite and recommend explicit setup/reconciliation without starting it or inventing policy.
3. Missing tracker/model/domain detail blocks only that capability. A local project without a tracker supports planning, diagnosis and direct local work; publication needs a destination and authority. No model policy means no autonomous assessment permission; an explicit prohibition is valid guidance, not incompatibility.
4. Propose only necessary deltas. A newer skill cannot import permissions or replace confirmed decisions. Existing conflicting guidance needs exact approval before reconciliation; unknown permission does not prevent unrelated read-only inspection.

Setup and the recommendation-only workflow advisor can operate before initialization. General non-project research or supplied-text writing needs no manufactured project. Safe state inspection by preflight, conflict resolution or handoff does not grant missing write/integration authority.

**Done:** each relevant responsibility has a meaningful source or a specific affected gap; no filename/template test substitutes for this comparison.

## 3. Author approved guidance and conditional pointers

Default homes below are options, not required files. A single existing contribution/workflow document can own several responsibilities. On a new project create `AGENTS.md`; preserve a valid CLAUDE-only authority or symlink/pointer arrangement on an existing project. Inspect dual files, nested rules and symlink targets before edits; unresolved contradictory authorities block conflicting writes.

| Home when useful | Content |
| --- | --- |
| `AGENTS.md` | Concise applicable rules and conditional pointers to the agreement and used capabilities |
| `docs/agents/workflow.md` or existing equivalent | Working agreement above; context may be inline |
| `docs/agents/project.md` or existing equivalent | Separate purpose, maintenance/operating ownership, resources and credible risks when that detail is useful |
| Existing model-policy home, otherwise approved `docs/agents/model-use.md` | Exact approved assessment permissions/prohibitions and provenance; use [model-use](model-use.md) only for relevant permission discovery/proposals |
| Existing tracker/label guidance, otherwise `docs/agents/issue-tracker.md` and `triage-labels.md` | Actual destination, capabilities, completion semantics and mapped roles; use [tracker integration](issue-tracker.md) for actual tracker work |
| Existing changelog/configuration, otherwise approved `CHANGELOG.md` | Evidence-backed history in the agreed convention; use [release setup](releases.md) for history work |
| Existing context map, otherwise `CONTEXT.md`; selective `docs/adr/` | Confirmed domain meanings and approved enduring decisions through [domain handoff](domain-records.md) |

A tracker may be a local task file; record its actual location and relationship representation rather than implying GitHub-native features. Preserve role/title mappings and readiness evaluation separately from publication; read back authorized assignments and relationships through the tracker owner.

Do not create empty glossary, ADR, tracker or model-policy artifacts. A settled assessment prohibition can live in the agreement. Keep operating context out of domain records and private personal profiles out of repository guidance. Risk, maintenance resources and collaboration preference are separate facts, not team-size or competence stereotypes.

### Technical ownership and communication

Propose these defaults for new guidance and follow them in setup itself. Preserve existing project rules, settled preferences and required confirmations. Record only actionable preferences; a request for technical detail now is not a request to change project policy.

- The lead owns routine design, implementation, checks, authorized coordination and in-scope repairs. Inspect specialist results and continue the authorized work; don't make the user pass findings between specialists. When used directly, a skill owns only its requested task. When delegated, it returns evidence to its lead without taking over the next stage or gaining new permissions.
- Reuse prior answers and inspect authorized sources before asking. Ask about unresolved intent, product behavior, scope, significant cost or risk, or permission when the user needs to decide. Explain why it matters, recommend what to do, and state the trade-off or uncertainty. Don't ask the user to choose routine methods. If a capability is unavailable, explain what it prevents and recommend a next step.
- Use plain language in updates, questions, findings, failures and completion. Say what happened or is proposed, who is affected, what was checked, what's uncertain, and what happens next when relevant. Make decisions, material blockers and safety warnings easy to find. Explain necessary terms and give technical detail or collaborate on technical choices when asked, without changing approval rules. Keep exact evidence, limits and requested formats in reports and handoffs; a check that wasn't run didn't pass. Don't require a fixed format for every response.

### Stage and authority wording

For new guidance, propose the [ordinary-workflow default](discovery.md#ordinary-workflow-default) for approval, preserving existing restrictions on reruns. State the following boundaries in the agreement:

- The user chooses stages. Routine technical ownership does not grant authority for another stage or action.
- Configured spec/ticket commands select scoped artifact publication without a second full-text approval of unchanged commitments. Draft/local/review-only requests override that default. New commitments, graph mutations and other consequential effects retain their exact approval gates; publication does not establish readiness.
- Ordinary delivery returns verified/partial/blocked results before PR preparation/publication. Offer the next stage without starting it. A later selected PR stage reuses current evidence; explicit compound requests may select multiple stages. Branch/commit/push permission is not PR or merge permission.
- Persistence is user-directed. Do not require handoffs, tickets, draft PRs or durable run reports merely because a session may end. Active owners, uncertain operations and repair/model usage still need safe accounting; a new session cannot assume unavailable conversation history or reset allowances.

Link actual project homes with read conditions: agreement before project work; glossary/relevant ADRs for terminology-dependent work; domain specialist for meaning/decision-record changes; tracker/roles before publication or scheduling; assessment policy before proposals/calls/service actions; release policy before impact/history work. Only link targets that exist after setup. Confirmed authorized glossary maintenance remains part of current work; reading definitions alone invokes no specialist. ADR creation/supersession requires explicit agreement and permission, preserving history. Missing domain capability blocks affected modeling, not unrelated work.

Generated guidance stands on its own: no installed Setup/Work On common-contract dependency and no copied package-reference paths. Commands should point to actual executable configuration rather than duplicate every script.

## 4. Maintain ownership and freshness

Each fact has one authoritative home. The responsible phase maintains confirmed authorized domain records through the domain specialist, changed operating policy through its approval owner, product commitments through their decision-maker, actual tracker roles/relationships through the tracker owner, and notable changes through the agreed changelog convention. Model policy changes preserve exact approval, provenance, shared limits and lifecycle restrictions; assessment packages own enforcement. Release/label changes reconcile affected automation and assignments only through an approved plan, never imply release authority.

Before completion, report affected documents and updates or justify no change. Resolve code/document conflicts through evidence and authority; neither silently overrides an accepted decision. Keep proposals distinct from approval and desired remote controls distinct from observed enforcement. Verify links, actual content and safe commands; link checks alone do not prove semantic correctness. An unchanged compatible rerun produces no substantive delta.

## Transition bridge

Project guidance can support migrated gates and legacy consumers without deleting live libraries or unique safeguards. Leave existing Work On library targets and their callers intact until their owners migrate together. A project restriction takes precedence over a package's broader default; identify incompatible effects instead of silently performing them. Legacy investigation still requires its ticket route, and legacy delivery still expects its PR handoff: those endpoints are **not yet migrated** to conversation-only diagnosis or delivery-before-PR. Report the affected route unavailable when it conflicts with selected stages; do not claim equivalent behavior, auto-publish to satisfy it, or force a new stage. Setup authors the agreement; it neither rewrites installed consumers nor retires their mechanics.
