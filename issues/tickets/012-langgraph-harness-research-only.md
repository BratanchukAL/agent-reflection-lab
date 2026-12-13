---
id: 012
title: LangGraph harness is research-only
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

Is an automated evaluation harness (LangGraph/LangChain, or an existing product such as the current Zoo Code harness) part of this map, or a later effort?

## Resolution

**Research only, no build.** A research ticket (019) surveys build-vs-reuse and produces a recommendation. Construction is ruled out of scope on the map.

Rationale:

- Adapter-readiness was already secured by the playbook format decision (ticket 003), so nothing here blocks on the harness choice.
- Building would consume the whole map and deliver none of the knowledge artifacts that justify the repository.
- The build-vs-reuse answer depends on facts not in the repo (what Zoo Code already exposes, what LangGraph gives for free), which is exactly what a research ticket buys.
