---
id: 005
title: Build the budget checker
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

Does the instruction-budget knowledge from `logs/instructions.md` become a skill, a tool, or both?

## Resolution

**Both: a skill that teaches the ceiling and the subtraction test, and a small `tools/budget-check` tool.**

Why a tool is warranted here specifically:

- The rule (~150–200 instruction ceiling, uniform decay beyond it) is not falsifiable by inspection; someone has to count.
- The subtraction test from `logs/instructions.md` is only meaningful against a measurement.

Scope of the tool, deliberately narrow:

- Count approximate instruction-like units and tokens in a target `SKILL.md` / mode file.
- Add known harness overhead (~50 instructions for Claude Code as the floor reference) and the project `AGENTS.md`.
- Flag when the total approaches or exceeds a configurable ceiling.
- Report, do not rewrite, do not gate.

Rejected: a full linter with per-vendor thresholds — the per-vendor data does not exist yet, and inventing thresholds would make the tool lie. Thresholds stay configurable with one documented default.

Note this ticket records the *decision*; the tool itself is built under [Build tools/budget-check](021-build-budget-check.md).
