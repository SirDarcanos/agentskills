---
name: create-changelog
description: Create the first concise Semantic Versioning CHANGELOG.md for a software project on an explicit user request; do not run automatically or replace an existing changelog.
disable-model-invocation: true
---

# Create a changelog

Create a human-readable `CHANGELOG.md` from evidence in the repository. Follow [the example changelog](references/example-changelog.md).

## Invocation

Start only when the user explicitly requests creation of the project's first changelog or invokes `create-changelog` by name, slash command or the runtime's explicit skill expansion. An expanded invocation counts only when it originates from the user's request. A missing changelog, source mention, quoted or agent-generated command, or another skill's recommendation does not activate this procedure. Without that user request, stop and leave the original task to its existing handler.

If a changelog already exists, use `/update-changelog` when available rather than replacing it. When it is unavailable, preserve the existing file and report that creation is unnecessary.

## Project context

For project work, reuse applicable project instructions and the existing working agreement once per context. Check relevant decision/effect authority, safety, verification/review, documentation and continuation guidance; equivalent layouts are valid. Missing or conflicting common guidance blocks dependent project work: name the gap and recommend explicit setup/reconciliation without starting it or inventing policy. A conditional tracker, model or domain gap blocks only that capability. A skill update does not change project permissions.

## Workflow

### 1. Establish the history

Inspect the project documentation, package metadata, tags, releases, commit history, merged pull requests, and issue references available locally. Determine:

- the public API or user-facing behavior;
- the latest released version and date;
- which changes are unreleased;
- which earlier releases have enough evidence to document accurately;
- the repository URL needed for version and issue links.

Reuse prior answers and choose which changes to include and where to put them from the inspected history. Ask when the intended history range, release version, or public impact cannot be established; explain what readers would see differently and recommend the supported scope or version if possible. Record only supported facts; leave undocumented history out rather than reconstructing it from guesses.

This step is complete when every planned release and entry has a repository source.

### 2. Select notable changes

Include changes relevant to users, operators, integrators, or security reviewers. Exclude routine refactors, formatting, test-only work, dependency churn without user impact, and raw commit-log noise.

Assign each entry to one of these non-empty sections, in this order:

1. `Breaking changes`
2. `Added`
3. `Changed`
4. `Deprecated`
5. `Removed`
6. `Fixed`
7. `Security`

Write one short sentence per bullet. State the observable change directly. Include only the context needed to understand its impact.

When an entry has a related issue, append a Markdown link to that issue, such as `([#123](https://github.com/OWNER/REPO/issues/123))`. Resolve bare issue numbers from the repository remote. A related pull-request link may follow the issue link, or appear alone when no issue exists. Add only links supported by repository evidence.

This step is complete when every notable sourced change appears once, under the correct heading, and every known related issue is linked.

### 3. Apply versions

Use Semantic Versioning for release numbers:

- major for incompatible public API changes;
- minor for backward-compatible functionality;
- patch for backward-compatible bug fixes.

Treat version selection separately from changelog presentation. If the public API impact is ambiguous, ask before choosing the release number.

Use `## [Unreleased]` for pending work. Put released versions below it in newest-first order as `## [X.Y.Z] - YYYY-MM-DD`. Use ISO 8601 dates. Add version comparison links when the repository URL and tags make them reliable.

This step is complete when every release number matches its documented impact and every released section has a date.

### 4. Write `CHANGELOG.md`

Create the file at the repository root. Preserve the preamble and layout shown in the example. Omit empty category headings. Include a release summary only when a breaking release needs a short migration note.

This step is complete when the Markdown renders clearly and the file contains no placeholders.

### 5. Verify

Check all of the following:

- versions are valid Semantic Versions and appear newest first;
- dates use `YYYY-MM-DD`;
- entries are concise, user-relevant, and not duplicated;
- breaking changes are prominent;
- every known related issue is linked to the correct issue URL;
- version comparison links resolve to the intended tags when included;
- no unsupported claims, local paths, credentials, or generated commit dumps remain.

In conversation, lead with what history readers can now find, what could be checked, and what is missing or still needs a decision. If a source is unavailable, explain what it prevents and recommend the smallest follow-up. Give technical detail when requested. Keep exact versions, terms, and links in the changelog; keep commentary separate. For a changelog-only response, return only the requested content when it can be delivered faithfully. Creating the changelog does not publish a release.

## Skill validation

Walk project work with compatible guidance, missing/conflicting common guidance, and a missing conditional capability against the entry's project-context check. Expect reuse, a specific dependent-work blocker with an explicit reconciliation recommendation, and only the affected capability blocked, respectively. No setup invocation, policy fabrication, delivery entry, README/license read or session artifact is required for ordinary execution.

When changing invocation instructions, inspect frontmatter and the body gate together. Walk explicit first-changelog requests and user-originated runtime expansions as positive cases; missing files, source mentions, quoted/generated commands and recommendations alone must not start creation. An existing changelog must take the preservation route above. Record these as static walkthroughs unless actual runtime invocation was exercised.
