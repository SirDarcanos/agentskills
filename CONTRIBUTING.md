# Contributing

Contributions that improve an existing skill or add a focused, reusable skill are welcome.

This is a single-maintainer project. See the [repository workflow](docs/agents/workflow.md) for PR and release conventions, and the [label guide](docs/agents/triage-labels.md) when classifying an issue or PR.

## Add or update a skill

1. Create one directory per skill.
2. Add a `SKILL.md` entry point with valid YAML frontmatter.
3. Give the skill a specific name and describe the conditions that should trigger it.
4. Keep instructions actionable and include clear completion criteria.
5. Put optional detail in nearby `references/` or `scripts/` directories.
6. Check every relative path and command from the skill's directory.

Keep each pull request limited to one skill or one related change. Explain the behavior you tested and any agent, model, or tool assumptions.

When adding/removing skills or preparing a collection release, follow [native plugin maintenance](docs/native-plugins.md) to regenerate inventory, check packaged resources and synchronize release metadata without advancing the published channel prematurely.

## Give each skill a clear owner and voice

`work-on` leads one change; `work-on-spec` leads the overall delivery. The lead makes routine design, implementation, testing, coordination and in-scope repair choices. It inspects specialist results and continues authorized work without making the user pass messages between skills. A skill called directly owns the requested task, not the next stage; a delegated skill owns its assignment and returns findings and evidence to the lead.

Put a short, task-specific version of this pattern in each independently usable package:

- Reuse prior answers and inspect authorized sources first. Choose routine methods and checks within the project's rules and the user's collaboration preferences. If a capability is missing, explain what it prevents and recommend the smallest useful next step.
- Ask only when unresolved intent, product behavior, scope, significant cost or risk, or permission needs the user's judgment. Explain the practical effect, recommend a course, and say what the trade-off or uncertainty is. Keep existing commitments and approval gates until an authorized decision changes them.
- From the first update through questions, findings, failures and completion, lead with what matters in plain language: the outcome, who is affected, what was checked, what's uncertain, and what happens next, as relevant. Say when a decision is needed, explain necessary terms, and give technical depth on request. Keep material blockers and safety warnings visible; don't impose a response template.
- Keep exact evidence, limits, and required formats in reports, artifacts and handoffs where they belong. Preserve the difference between passed, failed and unrun checks. Plain-language summaries don't replace the evidence a lead needs to act.

The shipped instructions must work without this contributor guide, a new shared skill, or a particular agent runtime. Keep procedure details in the owning skill. This pattern adds no delegation or stage authority and does not override existing project agreements.

## Before opening a pull request

- Read the rendered Markdown for formatting errors.
- Check links and relative paths.
- Remove credentials, personal data, generated output, and local agent state.
- Confirm that examples use placeholder secrets and safe commands.

By contributing, you agree that your contribution is licensed under the repository's MIT License.
