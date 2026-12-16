---
name: writing-for-agents
description: Write or revise agent-facing skills, instruction files such as AGENTS.md or CLAUDE.md, and guides reached through their references. Use when authoring or reviewing instructions that agents consume; preserve established meaning and authority while making actions, routing and completion checkable.
---

# Writing for agents

Make instructions usable at the point where an agent needs them.

## Invocation

Load this skill when creating, editing, or reviewing skills, agent instruction files, or referenced agent-facing documentation, including plain guides outside a skill package. No explicit invocation is required. Apply it within the existing task's authority; reviewing alone does not authorize edits.

## Project context

For project work, reuse applicable project instructions and the existing working agreement once per context. Check relevant decision/effect authority, safety, verification/review, documentation and continuation guidance; equivalent layouts are valid. Missing or conflicting common guidance blocks dependent project work: name the gap and recommend explicit setup/reconciliation without starting it or inventing policy. A conditional tracker, model or domain gap blocks only that capability. A skill update does not change project permissions.

For non-project supplied-text work, use the request's scope and authority without requiring project setup or a delivery workflow. Apply the agreement's required domain/document maintenance during authorized writing; optional session handoff storage is a separate choice.

## 1. Establish the writing boundary

Read the complete affected document, applicable project instructions and the authoritative sources for its facts, terms and permissions. Identify the intended reader, task, requested mode, owned files and what must remain unchanged. Inspect incoming pointers and relevant callers so a local edit does not silently change when another workflow runs.

Preserve established actors, actions, scope, requirement strength, exceptions, uncertainty and approval gates. A writing request is not authority to add policy, change product meaning, execute the documented workflow or update installed copies. Reuse prior answers and choose wording, organization and checks from the inspected sources. If sources conflict or a consequential commitment is missing, keep the affected meaning unchanged. Explain how each option would change what the receiving agent does, recommend a course with its trade-off, and report the exact decision needed; continue independent safe writing.

**Complete when:** the purpose, sources, allowed edits and protected meaning are identified, with consequential gaps separated from routine wording choices.

## 2. Organize around decisions and actions

Read [structure guidance](references/structure.md) when choosing pointers, splitting detail, or changing a skill's routing/frontmatter.

1. Put shared instructions in one authoritative home. Replace duplicates with pointers to that home without dropping unique exceptions or context. Respect existing ownership; if moving a rule needs approval, propose the move instead of creating a second authority.
2. Keep actions needed on every path in the main procedure. Put branch-specific or lengthy detail behind references whose wording states what the target contains and when to read it.
3. Write procedures as ordered actions. State inputs or preconditions where needed, observable completion criteria, and what happens on failure or unavailable evidence. Reference-only material can remain definitions or rules rather than a fabricated sequence.
4. Keep each definition beside its rules and caveats. Remove repetition and irrelevant exposition while preserving rationale needed for a decision.

**Complete when:** each procedure has an order and a checkable end, each required branch has a clear pointer, and each shared instruction has one identified owner.

## 3. Draft or revise within authority

Use concrete actors and verbs; name the artifact, decision or observation that proves completion. Prefer supported positive directions while keeping explicit safety boundaries. Replace vague commands such as “understand the system” with the evidence the next action requires. Verify discoverable commands, file layout and configuration rather than copying stale facts into prose.

Write directly by default. Optional companions may be invoked only when they are relevant, discoverable, compatible and demonstrably shipped by `SirDarcanos/agentskills`; this restriction travels with a copied package. Establish provenance from the project source/package metadata or a verified source revision, not the installed skill's name or proximity. Read the full candidate entry and applicable references before invoking it, and retain its own invocation, companion and permission gates. Any further companion invocation must satisfy this same project-shipped boundary. A relevant project-shipped prose editor can help with human-facing wording; it cannot decide agent workflow semantics or grant new authority.

An external installed documentation skill is not a fallback. When provenance is unknown, no suitable companion exists, or a helper cannot operate within this boundary, handle the writing directly and include any remaining specialist gap in the validation evidence. Do not install helpers or expand task effects.

**Complete when:** the draft matches the requested mode, preserves the source commitments and facts, and uses only permitted companions or direct writing.

## 4. Validate the affected paths

Follow [validation](references/validation.md) before returning any written or reviewed result. Check the actual affected files and incoming pointers, not only the intended diff. In a review, report defects without silently rewriting them. In an edit, correct authorized writing defects and recheck affected paths; permission or meaning changes return to their owner.

**Complete when:** affected links and anchors, applicable frontmatter/routing, rendered structure and named-environment instructions have inspected results or explicit verification gaps. Keep track of changed or inspected files, findings, preserved meaning, checks performed, unrun checks and the smallest next action. Distinguish authored examples and static checks from executed agent behavior even when no verification report is requested.

## 5. Return the requested result

- **Direct artifact-only request:** Return only the requested artifact or edit only the requested file when that can be done faithfully. Run the same validation, but do not append a report to the artifact or add a separate summary. An output-only review returns findings in the requested format, not a rewrite or an extra validation report.
- **Direct request with commentary:** Keep the explanation separate from the instructions. Lead with what the receiving agent can now do or what remains blocked, what was checked and the smallest next action. Name unavailable or unrun checks and explain what remains uncertain. Give technical detail when requested.
- **Delegated request:** Return the full evidence to the caller separately from the artifact: exact files and pointers, findings, preserved meaning, checks and results, unrun checks and their consequences, and the smallest next action within the assignment.

In every mode, keep material blockers and safety warnings visible. If a missing decision or check prevents faithful delivery, say what it blocks rather than presenting an incomplete or unverified artifact as ready.
