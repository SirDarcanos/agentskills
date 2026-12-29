# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.1.0] - 2026-12-29

### Changed

- Authorize required read-only reviews with delivery requests, including Security and any independent QA the technical lead requests for a specific regression risk. ([#190](https://github.com/SirDarcanos/agentskills/issues/190))

## [2.0.0] - 2026-12-28

### Breaking changes

- Require existing project guidance for project-oriented writing, `ask-jev`, `ask-nimble` and `build-with-nimble`; non-project supplied-text writing and named assessments remain available without setup, and model permissions stay unchanged. ([#141](https://github.com/SirDarcanos/agentskills/issues/141))
- Require meaningful project guidance before `implementation-preflight` branch writes; safe inspection remains available, and explicit branch policy takes precedence over incidental integration-branch names. ([#136](https://github.com/SirDarcanos/agentskills/issues/136))
- Group packages under `workflow/`, `writing/`, and `models/`. Update manual copy and symlink paths to include the group; skill names and installer selection do not change.

### Added

- Add native plugins for the full collection in Claude Code and Codex CLI. Fresh public installs passed in both clients; updates were tested in a local release simulation. The `npx skills` route remains available. ([#165](https://github.com/SirDarcanos/agentskills/issues/165), [#168](https://github.com/SirDarcanos/agentskills/issues/168))

### Changed

- Have agents investigate before asking, make routine technical decisions, and explain blockers in plain language without changing required output formats. Maintainers still decide scope and approvals. ([#174](https://github.com/SirDarcanos/agentskills/issues/174), [#178](https://github.com/SirDarcanos/agentskills/issues/178))
- Reuse existing project guidance across planning, delivery, and handoff instead of requiring a new setup or a saved report for every session. ([#132](https://github.com/SirDarcanos/agentskills/issues/132))
- Combine independent reviews into one verdict and continue repairs while they make measurable progress within scope. ([#180](https://github.com/SirDarcanos/agentskills/pull/180))
- Choose tests for the regressions they catch. Reuse existing coverage without dropping checks that guard against different failures. ([#186](https://github.com/SirDarcanos/agentskills/pull/186))
- Let `implementation-preflight` route branch preparation independently of the implementation command, skill, or workflow. ([#160](https://github.com/SirDarcanos/agentskills/issues/160))
- Let policy-authorized `ask-jev` and `ask-nimble` assessments run within shared budgets and existing permission gates, alongside explicit requests. ([#52](https://github.com/SirDarcanos/agentskills/issues/52), [#53](https://github.com/SirDarcanos/agentskills/issues/53))
- Let `github-repo-setup` configure existing repositories and accept approved setup handoffs while preserving unrelated settings. ([#10](https://github.com/SirDarcanos/agentskills/issues/10))

### Removed

- Move the three D&D skills out of this collection to [SirDarcanos/dnd-agentskills](https://github.com/SirDarcanos/dnd-agentskills); install or update them from that repository. ([#49](https://github.com/SirDarcanos/agentskills/pull/49))

### Fixed

- Preserve MIT notices when skills are copied independently and make `stay-positive`'s companion guidance portable outside sibling directories. ([#73](https://github.com/SirDarcanos/agentskills/issues/73))

## [1.6.0] - 2026-10-03

### Added

- Add `build-with-nimble` for application integrations, with composable decision design, local/self-hosted serving guidance, and validation checks.

## [1.5.0] - 2026-10-02

### Added

- Add command-only `ask-jev` for evidence-backed hosted judgments, with invocation-scoped disclosure and optional upstream TypeSafe guidance.

## [1.4.1] - 2026-10-01

### Added

- Add opt-in `ask-nimble` regression replay with synthetic fixtures and offline response-contract tests.

### Changed

- Improve `ask-nimble` with neutral evidence, comparison coverage and freshness checks, contrasting criteria, and up to four independent Choice, Noul, or Score judgments.

### Fixed

- Recognize Pi's expanded `ask-nimble` skill invocation without requiring the original slash command to remain visible.

## [1.4.0] - 2026-10-01

### Added

- Add command-only `ask-nimble` for evidence-backed local decisions, with direct-answer fallback and permission-based server management.

## [1.3.0] - 2026-09-10

### Added

- Add `implementation-preflight` to select or create the correct Git branch before an implementation workflow begins.

### Changed

- Expand `github-repo-setup` to configure direct-push, pull-request, development-branch, and bypass-exception workflows from explicit user choices.
- Make `github-repo-setup` explicitly user-invoked to prevent unintended remote and repository-wide changes.

## [1.2.0] - 2026-09-01

### Added

- Add `dnd-create-monster` and `dnd-speak-with-dead` for designing balanced monsters and rewriting Speak with Dead answers.
- Add `dnd-format-prose` for table-ready narration, boxed text, bestiary lore, and adventure lore.

## [1.1.0] - 2026-08-31

### Added

- Add `stay-positive` for constructive prose framing that preserves meaning, context, and necessary negativity.

### Changed

- Cross-referenced `stay-positive` in `slop-guard`.

## [1.0.0] - 2026-08-31

### Added

- Add a `github-repo-setup` skill with minimal project files, Dependabot, and secret-scanning safeguards.
- Add skills for creating and maintaining concise changelogs from repository evidence.
- Add `slop-guard` for auditing, editing, and drafting human-facing prose while preserving facts and voice.
- Add a README for each skill and a repository-level skill index.
