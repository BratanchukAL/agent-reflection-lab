---
id: 015
title: Scenario sourcing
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

Where do the 5–10 evaluation scenarios come from?

## Resolution

**Both, in sequence:** a seeded synthetic set now, mined real-failure scenarios as they accumulate.

Seed set (from the task examples in `logs/instructions.md`):

1. Create a new endpoint / function in an existing module.
2. Write a test for an existing function.
3. Fix a reported bug in a component.
4. Refactor a module without changing behaviour.
5. Add a config option threaded through an existing path.

Mining rule: when a reflection case records `failure_class: instruction_overload` or `tool_economy`, a replay scenario for that exact task is added to the corpus, because a real failure gives a real baseline to measure against.

Rejected: mined-only (starts at zero — the one available transcript is from another project and its tasks do not transfer); synthetic-only (never anchored to a failure that actually happened, so the corpus measures nothing).
