---
id: 003
title: Hybrid harness, adapter-ready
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

Which harness drives the reflection and evaluation loop: the current one manually, a purpose-built LangGraph/LangChain harness, or a ready-made one?

## Resolution

**Hybrid, adapter-ready.** Scenario playbooks are Markdown and are run manually in the current harness (Zoo Code) for v0.1. Their format is deliberately shaped — stable scenario ids, explicit model-profile tag, explicit pass/fail checklist — so a LangGraph adapter can drive them later without rewriting the corpus.

Rejected:

- **Own LangGraph harness now** — a multi-week build that would consume the entire map and deliver no knowledge artifacts.
- **Manual only, format unconstrained** — cheap now, but produces ad-hoc results that cannot be batched, so the metrics goal becomes unmeasurable.

Consequence: the build-vs-reuse decision for an automated harness became its own research ticket (019).
