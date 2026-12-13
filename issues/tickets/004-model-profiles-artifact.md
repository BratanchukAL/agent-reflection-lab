---
id: 004
title: Model profiles artifact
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

What artifact carries model portability, and what is authoritative?

## Resolution

**One authoritative `MODEL-PROFILES.md` at repo root, plus a single `models:` line in skill front-matter.**

The profiles file holds a section per vendor/family with: parameter class, context window, retrieval/attention behaviour, practical instruction ceiling, tool-calling reliability, known failure modes, and measured status.

Skill front-matter carries only a tag list referencing profiles, e.g.:

```yaml
models: [deepseek-v4.1-flash, gpt-frontier, local-small]
```

Rejected: per-skill compatibility matrices as the primary artifact — they duplicate profile data across skills and drift immediately. `MODEL-PROFILES.md` is authoritative; the front-matter line is a derived pointer, never a table.

Seeding policy is ticket 016.
