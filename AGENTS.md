# Agent instructions

## Repository purpose

This repository contains reusable skills for coding agents. Skills are grouped under `workflow/`, `writing/`, and `models/`; each skill directory is an independent package with `SKILL.md` as its entry point and optional supporting files beside it.

## Project context and workflow

Before planning or implementing, read [project context](docs/agents/project.md) and [workflow](docs/agents/workflow.md) for this single-maintainer repository's authority and delivery agreement. Before creating or scheduling issues, read [tracker guidance](docs/agents/issue-tracker.md) and [label mappings](docs/agents/triage-labels.md). For terminology-dependent work, read [CONTEXT.md](CONTEXT.md); for changes to meanings or decision records, follow the workflow's domain-modeling pointer. Check documentation impact before completion.

For #14 delivery-workflow design or implementation, read the [delivery contract](docs/design/delivery-workflow.md), its decision status, and the linked inventory/validation evidence before changing a phase or companion boundary.

For independent-review delegation, follow the standing bounded permission in [workflow authority](docs/agents/workflow.md#independent-review-permission). Before proposing model assessments or model-service actions, read [workflow authority](docs/agents/workflow.md#authority). No model-use policy has been separately approved here; optional assessment calls remain disabled. Link an authoritative model-use policy here only after separate approval.

For #48 composable-delivery work, read the [shared design](docs/design/composable-delivery.md), its acceptance status, inventory and validation mapping before changing specialist ownership or migration boundaries. The issue remains the product agreement; proposed design is not implementation or installation authority.

For #132 session-oriented workflow work, read the [accepted ownership and transition design](docs/design/session-oriented-workflow.md), its status, caller map and reading-path evidence before changing shared guidance, prerequisites or stage boundaries. [ADR 0003](docs/adr/0003-session-oriented-project-agreement.md) records the approved ownership change. Dependent delivery still requires accepted integration and its own authority; source changes do not update installed copies.

Before changing review ownership or repair stopping rules, read [ADR 0005](docs/adr/0005-delivery-review-and-repair.md) for the current decision and its limits.

## Working with skills

- Before authoring or reviewing a skill package or its supporting instructions, read [the source-independence decision](docs/adr/0004-skill-package-source-independence.md). Apply its instruction-portability check to the complete shipped procedure, including maintenance references and embedded prompts; source-development evidence is not a consumer prerequisite.
- Read a skill's complete `SKILL.md` before changing it. Follow the [contributor guidance on ownership and plain language](CONTRIBUTING.md#give-each-skill-a-clear-owner-and-voice) when writing its instructions.
- Resolve relative references from the directory containing `SKILL.md`.
- Keep trigger conditions in frontmatter specific enough to route matching requests without activating on unrelated work.
- Write ordered actions for procedures and checkable completion criteria for each workflow.
- Put branch-specific or lengthy reference material in a nearby file and link it from `SKILL.md` with a clear condition for reading it.
- Keep each instruction in one authoritative location.
- Preserve the skill author's tool names and runtime assumptions unless the change updates those assumptions across the whole skill.

## File conventions

A skill may use this structure:

```text
category/skill-name/
├── SKILL.md
├── references/
└── scripts/
```

Use lowercase kebab-case directory names. Keep `SKILL.md` at the skill root. Use relative links for files that ship with the skill.

## Validation

For each changed skill:

1. Read the rendered Markdown and check its frontmatter.
2. Follow every relative link from `SKILL.md` and confirm the target exists.
3. Check commands and scripts in the environment they name.
4. Verify that the description states when an agent should load the skill.
5. Review the diff for credentials, private data, generated files, and local paths that should remain portable.

The repository has no shared build or test command. Document any skill-specific validation in that skill.

## Pull requests

Keep a pull request focused on one skill or one related set of changes. State what behavior changed, how you validated it, and which agent runtimes or tools the skill expects.
