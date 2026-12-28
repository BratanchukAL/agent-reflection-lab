---
id: 024
title: Seed MODEL-PROFILES.md
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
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

## Resolution

Created [`MODEL-PROFILES.md`](MODEL-PROFILES.md) at repo root with the three seed rows from tickets 004 and 016, in English, lean and factual.

Preamble carries the honesty rule from ticket 016 (`unknown` is a first-class value, never a guess from marketing copy; every nontrivial claim names the observation behind it) and the relative `param_class` boundary (small / mid / frontier).

Fields per profile: `vendor`, `param_class`, `context_window`, `instruction_ceiling`, `tool_calling`, `known_failure_modes`, `measured`, `notes`.

Seed rows:

1. `## deepseek-v4.1-flash` — `measured: true`. `vendor: DeepSeek`. Observed failure mode recorded from [`logs/roo_task_dec-13-2026_2-44-15-pm.md`](logs/roo_task_dec-13-2026_2-44-15-pm.md) segments S003–S019: the orchestrator loaded the skill (S003), reasoned through a conflict between the skill's setup steps and its own mode prohibitions (S008), tried `new_task` delegation, was interrupted by the user (S014 error, S016), then had to `switch_mode` to code (S019). Recorded as mode-fit failure, not instruction-following. `param_class`, `context_window`, `instruction_ceiling`, and `tool_calling` stay `unknown` — one logged session (84 tool calls, 1 failed result, which was the user interruption, not a malformed call) is not a reliability measurement.
2. `## frontier-thinking-model (not yet run)` — all fields `unknown`, `measured: false`, `notes: not yet run`.
3. `## local-small-model (not yet run)` — all fields `unknown`, `measured: false`, `notes: not yet run`.

Rows 2 and 3 are placeholders only; no capability data invented. Every unmeasured field is the literal `unknown`, never blank.
