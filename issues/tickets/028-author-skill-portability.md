---
id: 028
title: Author skill-portability skill
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: [024]
assignee: null
created: 2026-12-13
closed: null
---

## Question

Author `skills/skill-portability/SKILL.md`: how to declare which model classes a skill is written for, and how to make a skill degrade gracefully when run on a model it was not written for.

## Scope boundary

This is **model** portability only (ticket 002). Harness portability is out of scope for this map and the skill must say so, so nobody rebuilds per-harness variants under its banner.

## Content

1. **The `models:` front-matter line** — the exact form from ticket 004, referencing profile keys in `MODEL-PROFILES.md`. Explain that this is a pointer, not a compatibility matrix.
2. **How a skill's assumptions change by model class** —
   - Context size: a skill whose steps assume large context must say so, and must offer a chunked path.
   - Parameter class: small models need fewer, sharper steps and explicit examples; frontier thinking models tolerate abstract rules.
   - Tool-calling reliability: a skill that depends on parallel or nested tool calls must declare it.
   - Vendor behaviour: differences in instruction-following at the periphery, and in refusal/verbosity patterns.
3. **Degradation rules** — how to write a skill so a weaker model fails safely rather than silently: state the minimum viable subset of steps, mark optional steps, and specify what to do when a required capability is missing (stop and report, never improvise).
4. **The honesty rule** — never tag a model the skill has not actually been exercised on; `MODEL-PROFILES.md` marks unmeasured profiles `unknown`, and a tag against an `unknown` profile is a test request, not a claim.

## Acceptance

- `skills/skill-portability/SKILL.md` exists and passes `budget-check`.
- The `models:` front-matter form is shown exactly as skills must write it.
- The four model-class dimensions each have a concrete authoring consequence, not a description.
- A degradation rule exists that tells the agent to stop rather than improvise.
- The model-only scope is stated explicitly and harness portability is named as out of scope.
