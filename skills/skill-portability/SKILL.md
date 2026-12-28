---
name: skill-portability
description: Teaches how to declare which model classes a skill is written for and how to make it degrade safely on a weaker model. Invoke when authoring a skill's models front-matter, reviewing a skill for model portability, or deciding whether a skill may be tagged for an unmeasured profile.
models: [deepseek-v4.1-flash]
origin: none
---

# skill-portability

For: declaring a skill's intended model classes and writing degradation rules so a weaker model fails safely.
Not for: a mode (composite stance) or a tool (deterministic script); harness portability is out of scope (ticket 002) — do not author per-harness variants under this skill.

## Purpose

For: the repeatable rule that binds skill front-matter to `MODEL-PROFILES.md`, checks the four model-class dimensions, and fails closed when a capability is missing.
Not for: measuring model capability; that is `MODEL-PROFILES.md` data and the honesty rule, not this skill.

## When to use

- A skill is being authored and needs its `models:` line.
- A skill is being reviewed for whether it can run on a weaker model.
- A tag would be added against a profile that is still `unknown`.

## The `models:` front-matter line

Write the exact form from ticket 004, referencing profile keys in `MODEL-PROFILES.md`:

```yaml
models: [deepseek-v4.1-flash]
```

- The line is a **pointer**, not a compatibility matrix: it lists profile keys, never per-skill capability tables, parameter counts, or context sizes.
- The data lives in `MODEL-PROFILES.md`; a key must resolve to a named profile section there.
- A tag against an `unknown` or unmeasured profile is a test request, not a claim.

## Authoring consequences by model class

1. **Context size.** If any step assumes a large context, say so in the step and offer a chunked path (for example, index then slice a transcript). State the minimum context the skill needs, or route the bulky read to a tool.
2. **Parameter class.** Write fewer, sharper steps for small models, with an explicit example per step; frontier thinking models tolerate abstract rules. Prefer concrete examples when the profile's `param_class` is `small` or `unknown`.
3. **Tool-calling reliability.** If the skill depends on parallel or nested tool calls, declare the dependency in the step and give a sequential fallback when `tool_calling` is `degraded` or `unknown`.
4. **Vendor behaviour.** Account for differences in instruction-following at the periphery and in refusal/verbosity patterns: keep critical rules at the start and end, and state expected output shape explicitly rather than relying on tone.

## Degradation rules

- State the **minimum viable subset** of steps a weaker model must complete; mark every other step optional.
- Mark optional steps with an explicit "optional" tag so a weaker model can skip them without improvising.
- When a required capability is missing, **stop and report the missing capability** (tool, context, parallel calls); never improvise a workaround.
- Fail closed: a partial result with an explicit stop is correct; a silent partial result is a defect.

## The honesty rule

- Never tag a model the skill has not actually been exercised on; a tag against an `unknown` profile is a test request, not a claim.
- Leave unmeasured profile fields `unknown` per `MODEL-PROFILES.md`; never fill them from marketing copy, model names, or inference.
- When only one model has run the skill, list only that profile key in `models:`.

## Boundaries

- Model portability only; harness portability (Cursor / Claude Code / Codex variants) is explicitly out of scope.
- Never improvise a workaround when a required capability is missing; stop and report it.

## References

- `MODEL-PROFILES.md` — profile keys, fields, relative `param_class` boundary, honesty rule
- `templates/skill-template/SKILL.md` — front-matter and body shape for skills
- `issues/tickets/002-portability-means-model-portability.md` — model-only scope
- `issues/tickets/004-model-profiles-artifact.md` — the `models:` front-matter decision
- `issues/tickets/016-profile-seeding.md` — seeding policy
- `skills/context-budget/SKILL.md` — instruction-ceiling consequences for model class
