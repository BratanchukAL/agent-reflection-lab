---
id: 002
title: Portability means model portability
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

Does "adapting skills for different agents" mean harness portability (Cursor / Claude Code / Codex / OpenCode skill-loading conventions), or model portability (parameter count, context window, vendor)?

## Resolution

**Model portability.** The user clarified that the original phrasing meant the model itself: parameter class, context size, vendor. Harness portability was named in the original Goals draft but is not what the effort is about.

Harness portability moved to the map's **Out of scope** section. It returns only if a second harness is actually adopted, and then as a fresh effort.

Consequence: the lab needs a model-profile artifact (ticket 004) so a skill can declare which model classes it was written for.
