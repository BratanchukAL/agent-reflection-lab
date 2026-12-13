---
id: 006
title: Reflection protocol derives from retro
status: closed
type: decision
label: wayfinder:grilling
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: 2026-12-13
---

## Question

Does the lab author a reflection protocol from scratch, reuse the upstream `retro` skill verbatim, or derive from it?

## Resolution

**Derive.** The lab's protocol is a documented extension of `.agents/skills/retro/SKILL.md`, taken as the seed. The user's own framing: "the skills can use retro as a base."

The upstream `retro` already covers: session reading, candidate categories (navigation, automated checks, coding standards, AGENTS.md size, tool economy, no-ops, information access), severity ordering, and pointers to `writing-for-agents`. Note it is declared `disable-model-invocation: true`, so it is user-invoked, not auto-selected.

What the lab's `session-retro` adds on top:

- The **model-profile dimension** — was the failure attributable to a specific model class (context size, parameter class, vendor behaviour)?
- The **instruction-budget dimension** — did the failure come from an overloaded steering file, and does `budget-check` confirm it?
- The **dispatch step** — decide tool / skill / mode / none per the rule in ticket 017.
- The **raw-transcript entry path** — archived logs, not just the live session (tickets 010, 020).

Rejected:

- **Author parallel protocol** — two protocols will drift, and every reader must learn both.
- **Reuse verbatim** — leaves the lab with nothing of its own and no path to modes or tools.

The delta is what makes the repository's thesis auditable.
