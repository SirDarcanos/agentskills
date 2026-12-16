---
name: stay-positive
description: Reframe human-facing prose constructively without forcing optimism or weakening meaning. Use when auditing, editing, or drafting prose, and when the user invokes stay-positive or asks to make writing more positive, constructive, encouraging, or less negative.
---

# Stay Positive

Treat positivity as a framing choice, not a sentiment requirement. Reframe negativity only when a constructive alternative preserves the meaning, context, facts, stakes, emotion, and recognizable voice.

## Invocation

Load this skill when the user:

- invokes `stay-positive` by name;
- asks to make prose more positive, constructive, encouraging, or less negative;
- asks to audit, edit, rewrite, review, or draft human-facing prose.

Apply it to prose meant for people, including articles, documentation, reports, feedback, correspondence, announcements, marketing copy, and fiction. For source code or structured data, apply it only to embedded human-facing prose.

Invocation authorizes consideration, not automatic brightening. Change only passages with a constructive alternative that preserves their purpose and meaning. When no such opportunity exists, leave the framing intact.

## Choose the mode

Infer the mode from the request and reuse prior answers. Choose routine editing and checks yourself. If the intended deliverable is still ambiguous, ask whether the user wants findings or revised prose, explain the difference and recommend a mode.

- **Audit:** Identify useful reframing opportunities without rewriting the prose.
- **Edit:** Revise supplied prose with the minimum effective changes.
- **Draft:** Write new prose using constructive framing where it serves the piece.

## Project context

For project work, reuse applicable project instructions and the existing working agreement once per context. Check relevant decision/effect authority, safety, verification/review, documentation and continuation guidance; equivalent layouts are valid. Missing or conflicting common guidance blocks dependent project work: name the gap and recommend explicit setup/reconciliation without starting it or inventing policy. A conditional tracker, model or domain gap blocks only that capability. A skill update does not change project permissions.

For non-project supplied-text work, use the request's scope and authority without requiring project setup or a delivery workflow.

## Workflow

### 1. Establish the writing contract

Determine the purpose, audience, context, intended effect, factual boundaries, and voice. For an edit or audit, read the full prose before judging individual lines. For a draft, use only supplied or verified facts.

When the `slop-guard` skill is installed, load it in the same mode and apply its voice, fidelity, and anti-slop checks. The skill that loads the companion owns the response format and decides when to ask the user for clarification. Apply the companion’s editorial checks, including those in its finish gate, without adopting its reporting or confirmation rules. If `slop-guard` loaded this skill, contribute only the framing checks and do not load it again.

**Complete when:** the requested mode and the boundaries that must survive are clear enough to proceed without guessing.

### 2. Classify the framing

Read [references/decision-guide.md](references/decision-guide.md) and [references/casebook.md](references/casebook.md).

Classify each potentially negative passage as:

- **Constructive opportunity:** a more positive or constructive frame preserves its meaning and function.
- **Necessary negativity:** the negative framing carries truth, stakes, emotion, characterization, warning, criticism, or voice and should remain.
- **Uncertain:** reframing might sanitize, distort, trivialize, or change the writer's intent.

Preserve necessary negativity and leave uncertain passages unchanged, including when applying `slop-guard`. Continue safe work elsewhere. If leaving a passage unchanged still delivers a faithful edit, do not stop the edit to seek confirmation. If the ambiguity blocks a faithful result, explain what the reframe could change, recommend keeping the original pending confirmation, and ask one focused question.

**Complete when:** every proposed reframe passes the decision guide and no meaningful negativity has been treated as a defect merely for being negative.

### 3. Produce the mode-specific result

In conversation, describe the effect on readers and what remains uncertain in plain language. Match the requested depth and keep comments outside the authored prose. If the user requests only the output and it can be delivered faithfully, add no commentary or confirmation question. Keep material blockers and safety warnings visible. In a delegated return, preserve exact passages, unresolved choices, warnings, material changes and verification evidence separately from the requested output.

#### Audit

Report material constructive opportunities without rewriting the prose. For each finding, provide:

- a short quotation or exact location;
- what the current framing does;
- why a constructive alternative would better serve the piece;
- the smallest useful correction.

Distinguish uncertain passages from recommended changes. State when no useful reframing opportunities exist.

#### Edit

Make the minimum effective edit. Preserve strong original lines and all necessary negativity. Return the revised prose or edit the requested file. When returning commentary, briefly summarize material changes and identify significant wording left unchanged because its intent is uncertain.

#### Draft

Choose framing that gives the reader clarity, agency, or a credible way forward when the facts support it. Keep negative language when the subject, purpose, or voice requires it. Do not invent a silver lining to resolve an uncertain framing choice.

### 4. Run the finish gate

Verify:

- **Meaning:** The actors, actions, scope, causality, modality, and conclusions still match the source or brief.
- **Context:** The rewrite has not hidden stakes, power differences, conflict, harm, or uncertainty.
- **Emotion:** Grief, anger, fear, disappointment, and other legitimate emotions retain their force when they matter.
- **Function:** Warnings still warn, criticism still criticizes, refusals remain clear, and consequences remain visible.
- **Voice:** The result sounds like the intended writer rather than a motivational speaker or corporate announcement.
- **Restraint:** Every positive change earns its place; no optimism, reassurance, praise, or solution was invented.
- **Uncertainty:** Ambiguous passages remain unchanged; ask for confirmation only if ambiguity blocks a faithful result.
- **Mode:** The result follows the Audit, Edit, or Draft contract and honors a faithful output-only request.
- **Slop:** When `slop-guard` is installed, its applicable editorial finish checks also pass.

If any check fails, revise and run the gate again.

## Skill validation

When changing this package, check frontmatter, Markdown and all internal links in a copy without siblings. Walk project work with compatible guidance, missing/conflicting common guidance, and a missing conditional capability against the entry's project-context check. Expect reuse, a specific dependent-work blocker with an explicit reconciliation recommendation, and only the affected capability blocked, respectively. No setup invocation, policy fabrication, delivery entry, README/license read or session artifact is required for ordinary execution. Also walk non-project supplied-text constructive-framing requests without setup and preserve the companion-loading rule above. Label static walkthroughs separately from executed agent trials.
