# Stay Positive

An agent skill for making prose more constructive when the change preserves its meaning, context, facts, stakes, emotion, and voice.

Stay Positive does not force optimism. It leaves necessary negativity intact and treats grief, warnings, criticism, accountability, firm boundaries, conflict, and technical failure as meaningful rather than defects to polish away.

## How it works

The skill supports three modes:

- **Audit:** Reports useful reframing opportunities without rewriting the prose.
- **Edit:** Makes the minimum effective changes to supplied prose.
- **Draft:** Uses constructive framing where it serves the purpose and facts.

Potentially negative passages are classified as constructive opportunities, necessary negativity, or uncertain. The skill leaves uncertain passages unchanged and edits clear passages where possible. If that still gives you the output you asked for, an output-only result contains no commentary or questions. The skill asks for confirmation when ambiguity blocks a faithful result.

When `slop-guard` is installed, Stay Positive loads it in the same mode so constructive framing also preserves voice and avoids generic prose. Resolve that companion through your agent's skill catalog or an explicitly configured location; it need not be installed beside Stay Positive. Without it, Stay Positive remains usable on its own.

## Example requests

```text
Use stay-positive to audit this feedback. Do not rewrite it.
```

```text
Edit this email so it is constructive without softening the refusal.
```

```text
Draft an encouraging project update from these facts. Keep the missed deadline and its consequences clear.
```

The skill may also activate during prose reviews, edits, and drafts. It changes only framing that can become more constructive without losing meaning or context.

## What it protects

- facts, responsibility, severity, and uncertainty;
- legitimate emotion and intentional negative tone;
- warnings, criticism, refusals, and consequences;
- characterization, satire, irony, quotations, and technical terms;
- the writer's recognizable voice;
- uncertainty that requires the user's judgment.

It never invents hope, praise, progress, agency, lessons, solutions, or silver linings.

## Files

```text
stay-positive/
├── SKILL.md
├── README.md
└── references/
    ├── casebook.md
    └── decision-guide.md
```

- [`SKILL.md`](SKILL.md) defines invocation, modes, workflow, and the finish gate.
- [`references/decision-guide.md`](references/decision-guide.md) distinguishes constructive opportunities from necessary or uncertain negativity.
- [`references/casebook.md`](references/casebook.md) provides apply, preserve, and ask examples.

## Project context

Project work requires the target's existing working agreement or meaningful equivalent; missing or conflicting guidance is reported for explicit reconciliation, not replaced by this skill. Non-project supplied-text work remains usable without setup. No delivery workflow is required for ordinary writing; results need no automatic handoff artifact.

## Install

From the repository root, install the skill for a supported coding agent:

```bash
npx skills add SirDarcanos/agentskills --skill stay-positive
```

You can also copy the `stay-positive` directory into your agent's skill discovery path.
