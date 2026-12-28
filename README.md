# Agent skills for turning ideas into software

[![skills.sh](https://skills.sh/b/SirDarcanos/agentskills)](https://skills.sh/SirDarcanos/agentskills)

The skills I use to take an idea through planning, coding, checks, and review. Describe what you want to your coding agent; these instructions help it work through the steps and bring important decisions back to you.

You decide what the software should do, weigh significant trade-offs, and approve changes that need your permission. The agent handles routine technical choices. You can ask to work through the design together or get more technical detail at any point.

## Get started

**1. Choose your installation route:**

Native plugins install the complete **Agent Skills** collection (`agentskills`) for Claude Code and Codex CLI. The public route requires a [published 2.0.0 or later release](https://github.com/SirDarcanos/agentskills/releases); use the general route below if no native release is available. Isolated Claude and Codex installation, update and skill discovery checks passed. Check the support matrix for public delivery status. See the [installation guide and support matrix](docs/installation.md) for native commands, Copilot/VS Code plugins, Gemini direct skills, updates and safe migration.

For now, or for selective/editable copies, use a skills-capable agent plus Node.js/`npx` and install from your terminal:

```bash
npx skills add SirDarcanos/agentskills
```

Choose your agent, installation destination, and the workflow skills, including `setup-project`. Check before replacing same-named skills. Writing and model skills are optional; additional models aren't needed for the delivery workflow.

**2. Set up your project in your agent:**

```text
/setup-project
```

It checks the project and proposes working conventions for your approval, reusing decisions you've already made. For GitHub projects, it also coordinates repository, security, and issue-tracker setup. Use it to establish or update conventions; a project with compatible guidance doesn't need setup.

**3. Describe your idea:**

```text
/shape-work I want people to book places in my classes.
```

Answer the questions and agree on what to build. Then ask the agent to deliver it:

```text
/work-on the booking tool we agreed on
```

`work-on` handles the technical steps, relevant checks, independent review, and a plain-language change report. Read what was checked, note any gaps, and try the result yourself.

Examples here use standalone skill names. With the Claude Code plugin, use `/agentskills:setup-project`, `/agentskills:shape-work` and `/agentskills:work-on` instead. Codex's native resolver exposes `agentskills:work-on`, used as `$agentskills:work-on`. Follow the [client-specific invocation guidance](docs/installation.md), not a universal slash-command assumption. Skill requests go in your agent, not your terminal; support varies by runtime. Skills may require companions and tools: see the [setup requirements](workflow/setup-project/README.md#install-and-requirements) and [delivery requirements](workflow/work-on/README.md#install-and-dependencies). Installation supplies instructions, not missing tools or permissions.

## Pick the work you need

Follow the [session workflow guide](docs/workflow-guide.md) for planning, selected artifacts, later delivery, feedback before PR publication, and explicit session transfer. Separate sessions keep context focused; they are not an enforced pipeline.

You can name a skill directly or describe the job in ordinary language. You don't need to run every skill for every change.

| Your situation | Start with |
| --- | --- |
| You need to work out what to build | [`shape-work`](workflow/shape-work/) |
| You have one clear change or an existing issue | [`work-on`](workflow/work-on/) — give it the request, issue number, or URL. |
| Larger work needs a lasting agreement and tasks | [`write-spec`](workflow/write-spec/), then [`write-tickets`](workflow/write-tickets/) when a breakdown is useful. Configured artifact commands select publication; draft/local overrides and consequential scope/relationship approval still apply. |
| You want to deliver a specification across its tasks | [`work-on-spec`](workflow/work-on-spec/) — give it the spec reference. It needs tracker access, separate coding-agent capability, and permission to use it. |
| You want a review of existing changes | [`review-delivery`](workflow/review-delivery/) |

For a small change, go straight to `work-on`. It's accountable for that change; `work-on-spec` is accountable for delivery across the specification. If the lead uses specialists within existing permissions, it checks their results and continues the agreed work without asking you to relay their findings. A skill you call directly handles just the task you requested.

### Bugs

Describe what you expected, what happened, and how to reproduce it if you know. The agent can load [`investigate-bug`](workflow/investigate-bug/) when it recognizes a bug needs diagnosis, or you can ask directly:

```text
/investigate-bug Cancelling a booking doesn't free up a place in the class.
```

It returns the diagnosis and evidence for a fix in conversation; no ticket or tracker access is required. It can recommend direct work or ticket creation, but an investigation-only request stops before repair. Ask `work-on` to deliver a bounded ready fix from the current evidence, or explicitly request investigation-and-ticket or investigation-and-fix work. Those selected stages retain their own authority and capability gates.

### Moving to another session

```text
/handoff Continue investigating the booking cancellation bug.
```

[`handoff`](workflow/handoff/) runs only when requested. Give the next agent the returned file path. For later resumption, supply an approved durable destination: temporary files can disappear. It writes context, not permission to start the next task.

## What to expect

From the first update to the final report, expect plain language about what matters: who is affected, what was checked, what is still uncertain, and what happens next. Important failures and safety warnings belong in the answer, not just in a log. The agent keeps exact technical evidence available and can explain it in more depth if you ask.

For a routine choice, expect “I'll check what happens when someone cancels a booking,” not a request to choose a testing method. When a decision is yours, expect a recommendation and the trade-off: “I recommend letting people on the waitlist claim freed places themselves. Automatically booking the next person could help fill classes faster, but it might reserve a place they no longer want. Should people on the waitlist claim places themselves?”

If a tool, permission, check, or required independent review is missing, the agent should explain what that prevents and recommend a next step. Building does not grant permission to merge, deploy, or release. Skills and reviews can still miss problems; use qualified technical review for software handling sensitive data, money, or other high-stakes operations.

## More

[All skills and their requirements](docs/skills.md) · [MIT license](LICENSE)

Copy complete skill directories when installing manually, including their references and license notices. Repository updates don't refresh separate installed copies; native plugins have client-specific update operations. Before changing routes, [preserve local edits and resolve duplicates deliberately](docs/installation.md#migrate-existing-copies-safely).

---

These skills were largely inspired by [Matt Pocock's skills](https://github.com/mattpocock/skills). Thanks, Matt, for sharing your work.
