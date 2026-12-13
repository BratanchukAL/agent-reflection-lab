---
id: 018
title: Done means a walkable demo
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

What is the acceptance test that closes this map?

## Resolution

**A walkable demo**, all four conditions true:

1. Every artifact in the v0.1 inventory (ticket 009) exists and is committed.
2. `logs/0001-*` records a full loop: raw transcript in, extraction, failure classification, dispatch decision, artifact shipped, acceptance checklist filled, replay result recorded.
3. `tools/budget-check` runs clean on every committed skill and mode file, or its findings are explicitly accepted with a reason.
4. A fresh reader, given only `README.md` and the repository, can reproduce one loop without asking the maintainer anything.

Rejected: deliverables-exist-only (leaves the thesis unproven — the README would claim a capability that was never exercised); requiring two independent cases (doubles the work and belongs in **Not yet specified**, since we cannot yet say what the second case should stress).
