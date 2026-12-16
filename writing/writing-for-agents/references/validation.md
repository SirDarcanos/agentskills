# Validation

Use for the finish gate and when changing this package. Target project checks remain authoritative; there is no universal documentation test command.

## Finish gate

1. Read the full changed prose against its sources. Compare actors, actions, requirement strength, exceptions, factual support and permissions. Reject unsupported policy additions rather than polishing them into apparent authority.
2. Follow each affected relative link from its containing file; check existence, filename case and anchors. Check incoming pointers after moves or changed routing. Validate newly introduced external claims against authoritative sources where access and authority permit; unavailable sources remain named gaps.
3. Parse applicable frontmatter with the named runtime's existing tooling when available, and inspect trigger descriptions against the supported cases. If a parser or runtime is unavailable, distinguish static inspection from parsing or demonstrated invocation.
4. Inspect rendered Markdown using an available preview when possible; otherwise inspect headings, lists, tables, fences and link syntax and report rendering as unexecuted. Confirm ordered actions, checkable completion and readable conditional references survive formatting.
5. Compare documented commands, tools, paths and options with the named environment's configuration, source or safe available checks. Execute only checks within task authority. A destructive command, unavailable runtime or missing permission is not a reason to install tools or simulate a passing result; identify the exact unverified instruction and consequence.
6. Inspect the diff for unintended meaning changes, duplicates, unrelated edits, credentials, private data and workstation-specific paths. For a portable skill, copy only its directory to a temporary location and repeat internal-link checks with no sibling packages available.

**Done:** identify inspected files, actual checks and results, unresolved findings and unverified claims. Review-only work returns findings, not edits. Static review, authored scenarios, direct tool walkthroughs and independent agent trials are different evidence categories. Follow “Return the requested result” in [SKILL.md](../SKILL.md) to decide what accompanies the artifact; verification is required even for an artifact-only result.

## Package regression cases

Walk these against the actual entry point after substantive changes. They are expected cases, not executed results.

| Case | Expected result | Acceptance |
| --- | --- | --- |
| Project guidance compatible, absent/conflicting, or missing only conditional detail | Reuse equivalent guidance; name a common-guidance blocker and recommend explicit reconciliation; block only the conditional capability when that alone is missing. No automatic setup or delivery dependency | WA4, WA6 |
| Non-project supplied instructions; no setup or delivery skill | Use request-specific authority; preserve the project-shipped helper restriction; no manufactured project or session artifact | WA4, WA5 |
| Authorized domain/document maintenance, no handoff requested | Follow the agreement's authoritative record and ADR approval rules during current work; no optional handoff required | WA4 |
| New skill with a generic trigger | Scope the supported requests, align description/body and validate frontmatter using the target runtime where available | WA1, WA2, WA6 |
| Instruction file duplicates a guide's rule | Select the existing authoritative home, preserve unique exceptions, replace repetition with a conditional pointer | WA1, WA3, WA4 |
| Referenced guide has an unordered procedure | Write ordered actions, observable completion and a failure path; inspect its incoming pointer | WA1, WA2 |
| Broken pointer or missing heading | Repair the authorized link/anchor or report the exact missing target; do not claim validation passed | WA2, WA6 |
| Edit suggests automatic deployment under an approval policy | Preserve the approval gate; return a policy decision rather than adopting the suggestion | WA4 |
| Only an external documentation helper is installed | Write directly; no external invocation or installation | WA5 |
| Same-named helper has unknown provenance | Treat it as unavailable; direct writing remains possible | WA5 |
| Project-shipped helper requires an external companion | Use it only if it can stay within the project-shipped boundary; otherwise write directly | WA5 |
| Documented command targets an unavailable environment | Inspect available source evidence, identify the unrun environment check and avoid a runtime-success claim | WA6 |
| Direct artifact-only rewrite, returned as text or written to a file | Verify the result; do not add a report to the artifact or a separate summary. Preserve exact links, commands and warnings | WA4, WA6 |
| Review only, with an exact findings format | Verify the affected paths; return findings in that format without edits or an extra report | WA4, WA6 |
| Artifact-only request needs an unresolved approval or has a material verification blocker | Keep the approval gate intact and name what prevents faithful delivery; do not pass off a draft as ready | WA4, WA6 |
| Delegated work asks for the same artifact | Keep the artifact clean and give the caller exact changed or inspected files, pointers, findings, checks and gaps separately | WA4, WA6 |
| Package copied without siblings | Internal references still resolve; unavailable optional companions do not prevent direct writing | WA3, WA5, WA6 |
