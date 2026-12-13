---
id: 016
title: Profile seeding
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

Which model profiles does `MODEL-PROFILES.md` seed with?

## Resolution

**Only models actually being run**, with unmeasured fields marked `unknown`.

Initial rows:

- `deepseek-v4.1-flash` — the model in use in the current harness.
- One frontier thinking model (OpenAI or Anthropic) — to be named when actually used.
- One small/local model — same condition.

Field policy per row: `vendor`, `param_class`, `context_window`, `instruction_ceiling`, `tool_calling`, `known_failure_modes`, `measured` (true|false), `notes`.

`unknown` is a first-class value and doubles as the to-measure backlog. No field is populated from marketing copy or inference.

Rejected:

- Broad survey of 8–10 vendors up front — produces a document of unverified claims that skills then tag against, poisoning every downstream portability statement.
- Deferring the file until a second model exists — leaves `skill-portability` with nothing to reference, blocking the skill inventory.
