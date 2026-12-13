---
id: 024
title: Seed MODEL-PROFILES.md
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: null
---

## Question

Create `MODEL-PROFILES.md` at repo root with the seed rows decided in tickets 004 and 016, so `skill-portability` and every skill's `models:` front-matter have something real to reference.

## Structure

One `##` section per profile. Fields per profile:

- `vendor`
- `param_class` — small / mid / frontier (relative, with a note on what the boundary means)
- `context_window`
- `instruction_ceiling` — measured, or `unknown`
- `tool_calling` — reliable / degraded / unknown, with the observed failure mode
- `known_failure_modes`
- `measured` — true only if this repo has actually run it
- `notes`

Plus a preamble stating the honesty rule: `unknown` is a valid value, never a guess from marketing copy, and every nontrivial claim needs the observation that produced it.

## Seed rows

1. `deepseek-v4.1-flash` — the model in use in the current harness.
2. A frontier thinking model — named only when actually used; until then record it as a placeholder section marked `not yet run`.
3. A small/local model — same condition.

Do not invent capability data for rows 2 and 3. An empty, honestly labelled section is the correct output.

## Acceptance

- File exists at repo root.
- Every `unknown` field is explicitly `unknown`, not blank.
- The preamble states the honesty rule.
- Row 1 contains at least one observation that came from this repository's own sessions, not from documentation.
