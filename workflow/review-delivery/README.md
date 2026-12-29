# Review Delivery

Get one verdict from independent **Standards**, **Spec** and **Security** reviews. Security checks documented obligations against existing evidence. The report groups duplicates, preserves each original and explains the evidence for disputed findings. Unresolved material disagreements block clearance. Scope includes committed changes, staged and unstaged work, and relevant untracked files. Pinned manifests and a final freshness comparison keep old reviews from covering new work.

By default, the skill reviews uncommitted changes. You can also specify a commit, a branch to compare against, or a pull request by number or URL. For example, “Review my changes against `main`” or “Review PR #123.”

The skill also accepts bounded single-change or integrated-spec handoffs. Loading it does not authorize delegation. Review Delivery is the maintained review owner. Retiring an installed `code-review` copy is a separately approved migration, not an effect of invocation or a repository merge.

## Install

After approving installation:

```sh
npx skills add SirDarcanos/agentskills --skill review-delivery
```

Alternatively, copy or link this entire directory, including its [MIT notice](LICENSE), into your runtime's discovery path. Inspect colliding installations before replacement. No sibling `work-on` directory or legacy review command is required. Callers discover the package, read its complete entry point and selected references, and check semantic compatibility rather than relying on a name or version string. Record the resolved source/revision and recheck when it changes. Repository merges do not update separately copied installations.

## Reviewer guides

The technical lead can request a separate [QA review](references/reviewers/qa.md) of a specific regression risk, even if no test files changed. For example, would the tests catch a retry sending a receipt twice? In standalone reviews the coordinating agent makes this call. Once requested, QA is required for that scope, including on re-review.

Each reviewer must read their entire assigned guide before deciding what applies: [Standards](references/reviewers/standards.md), [Spec](references/reviewers/spec.md), [Security](references/reviewers/security.md) or [QA](references/reviewers/qa.md). The lead checks the report against the guide. Missing or incomplete coverage blocks the verdict from clearing.

## Requirements and limits

Consume the target project's meaningful agreement and relevant instructions, independent of filenames or Setup origin. Missing common authority/safety/verification guidance gets a specific reconciliation recommendation, not automatic setup. Ordinary same-session reports may stay in conversation; persistence is user-selected. Active ownership, uncertain operations and spent allowances still require safe accounting.

- File inspection and actual project instructions, approved spec/brief, raw verification evidence.
- Permission and runtime support for distinct read-only reviewer contexts, independent of authors and each other's conclusions. An explicit delivery request under the current Work On rules covers required read-only reviews, including Security and any QA requested by the technical lead for that scope. Check the original grant and applicable restrictions; an older, narrower grant may need separate permission. Do not ask again for permission already established. Standalone callers establish their own permission. They may run sequentially; finite bounds and separately inspectable results are required.
- Standalone review uses its own bounded root. For delivery handoffs, discover a compatible `work-on` conditional coordination library (not its delivery procedure or old universal contract) with shared capacity, root launch ownership, lifecycle and finding-lineage limits. Reading the library does not invoke delivery. Missing or incompatible library blocks delegated delivery review, not standalone review; no sibling layout is required.
- Git for Git comparisons; an authorized before/after manifest outside Git.
- Optional Python 3.9+ and Git for the shipped scope fingerprint helper. It uses only the standard library, captures explicit file paths and does not discover scope, run reviewers or repair findings.

Request another review whenever needed. There is no round limit, even if the caller must pause repairs. Each assignment still has a finite bound.

Missing independence or material scope/evidence blocks delivery acceptance. Lead self-review remains useful but is not independent review. No hosted service, model voting, installation or global command replacement is required. Reports do not imply merge or release permission.

Read [SKILL.md](SKILL.md) for the procedure, [handoff](references/handoff.md) for standalone/caller inputs and dependency behavior, [scope](references/scope.md) for fingerprinting and freshness limits, [report](references/report.md) for findings, and [validation](references/validation.md) for portable local checks and behavioral trial scenarios. Keep this whole directory when copying the package. Isolated copying and helper tests verify packaging, not how a particular runtime discovers or invokes the skill.
