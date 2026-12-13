---
id: 010
title: Two-stage extraction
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

Does the reflection protocol consume raw session transcripts, or pre-distilled notes written by a human?

## Resolution

**Two-stage: a cheap mechanical extraction pass feeding a judgement pass.**

The added example, `logs/roo_task_dec-13-2026_2-44-15-pm.md`, is 23,228 lines — larger than any single agent context, and it is a raw Roo transcript from another project (`ai-legal-assistant`). This rules out whole-file reading outright.

Stage 1 — **extract** (mechanical, ticket 020): chunk by turn boundaries, index tool calls, count failures and retries, emit a navigation surface.

Stage 2 — **reflect** (judgement, `session-retro`): read the index and targeted chunks, classify the failure, form the hypothesis, dispatch per ticket 017.

Rejected:

- **Human-preprocessed input only** — contradicts the repository's thesis; the point is that the agent does the analysis.
- **Current-session-only reflection** — the whole `logs/` premise is archived transcripts. Also unusable here, since the only transcript available is from a different project.
