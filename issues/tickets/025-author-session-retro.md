---
id: 025
title: Author session-retro skill
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [020, 022, 024]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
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

## Resolution

Authored the centrepiece reflection protocol at [`skills/session-retro/SKILL.md`](../../skills/session-retro/SKILL.md), derived from upstream `.agents/skills/retro/SKILL.md` (ticket 006) rather than forked. Front-matter follows the skill template with `models: [deepseek-v4.1-flash]` and `origin: .agents/skills/retro`.

What the skill adds over upstream `retro`:

- **Raw-transcript entry path** — reading a whole transcript is explicitly prohibited; the two-command alternative is `uv run log-extract <transcript> --index` then `uv run log-extract <transcript> --slice S012`.
- **Model-profile dimension** — every candidate is checked for context-size, parameter-class, or vendor tool-calling attribution against `MODEL-PROFILES.md`, keeping `unknown` rather than guessing.
- **Instruction-budget dimension** — confirmed with `uv run budget-check <path> --verbose`, citing the subtraction test from `logs/instructions.md`.
- **Dispatch step** — the full tool → skill → mode → none rule from ticket 017, stated inline so the reader does not need the map.
- **Case output** — a `logs/NNNN-slug.md` copy of `templates/reflection.md` with `output:` and the artifact's acceptance checklist.

Upstream `retro` categories (navigation, automated checks, coding standards, global AGENTS.md, tool economy, no-ops, information access), severity ordering, and the implementation-vs-review context-pressure insight are reused verbatim where they apply. Upstream `.agents/skills/retro/SKILL.md` is untouched.

`budget-check` evidence (`uv run budget-check skills/session-retro/SKILL.md`):

- ceiling 150, harness baseline 0: 18 instructions, total 18, headroom 132, verdict `ok`, tokens~1231.
- ceiling 150, harness baseline 50: 18 instructions, total 68, headroom 82, verdict `ok`.

The worked case that will exercise this skill is ticket 031 (`logs/0001-*`); the budget numbers above are recorded here until that case carries them.
