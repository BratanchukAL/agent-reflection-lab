---
id: 025
title: Author session-retro skill
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: [020, 022, 024]
assignee: null
created: 2026-12-13
closed: null
---

## Question

Author the lab's reflection protocol at `skills/session-retro/SKILL.md`, derived from `.agents/skills/retro/SKILL.md` per ticket 006. This is the centrepiece skill: the thing that makes the repository's thesis operational.

## Derivation, not duplication

Read `.agents/skills/retro/SKILL.md` first. Reuse its structure and its candidate categories verbatim where they still apply (navigation, automated checks, coding standards, AGENTS.md size, tool economy, no-ops, information access; the implementation-vs-review context-pressure insight). State the origin in front-matter: `origin: .agents/skills/retro`.

Do not copy the file wholesale. The value is the delta.

## What session-retro must add

1. **The raw-transcript entry path.** Upstream `retro` reads the live session. This skill must handle an archived transcript of arbitrary size, via `tools/log-extract` (ticket 020): call `--index` first, read the index, then `--slice` only the segments that matter. State explicitly that reading the transcript whole is forbidden.
2. **The model-profile dimension.** For every candidate finding, ask whether the failure is attributable to the model class: context size exceeded, parameter class too small for the instruction count, vendor-specific tool-calling weakness. Reference `MODEL-PROFILES.md`.
3. **The instruction-budget dimension.** Ask whether the failure came from an overloaded steering file, and confirm with `tools/budget-check` rather than by impression. Reference the subtraction test from `logs/instructions.md`.
4. **The dispatch step.** After the candidate list, apply the ordered rule from ticket 017: tool, then skill, then mode, then none. State the rule in full inside the skill; do not assume the reader has the map.
5. **The case output.** Produce a `logs/NNNN-slug.md` file conforming to `templates/reflection.md`, with the acceptance checklist for whatever artifact was chosen.

## Constraints

- The skill must pass `tools/budget-check`. If the rule set does not fit the ceiling, cut categories, do not raise the ceiling.
- Front-matter `description` must make clear both what it does and when to invoke it, since that description is what agents see.
- Keep the upstream file untouched.

## Acceptance

- `skills/session-retro/SKILL.md` exists, has `origin` front-matter, and cites `log-extract`, `budget-check`, `MODEL-PROFILES.md`, and `templates/reflection.md`.
- The dispatch rule appears in full and in the correct order.
- Reading a whole transcript is explicitly prohibited, with the two-command alternative given.
- `budget-check` verdict is `ok` or `near`, with the number recorded in the case that produced this skill.
