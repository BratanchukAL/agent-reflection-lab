---
name: session-retro
description: Turns an archived coding-agent session transcript into a reflection case and a dispatched artifact (tool, skill, mode, or none). Invoke after any failed, costly, or surprising agent session, or when a reflection case at `logs/NNNN-slug.md` must be produced from a raw transcript.
models: [deepseek-v4.1-flash]
origin: .agents/skills/retro
---

# session-retro

For: deriving a lab skill from an archived session transcript and shipping the correction the session earns.
Not for: a mode (composite stance) or a tool (deterministic script); see the dispatch rule below.

## Purpose

For: the repeatable behavioural rule that reads one session, classifies its failures against model profiles and instruction budget, and dispatches the fix.
Not for: authoring the artifact; this skill decides what artifact to author and records the case.
Derived from `.agents/skills/retro/SKILL.md` (ticket 006); reuse its categories, add the lab's dimensions.

## When to use

- A session failed, looped, exceeded its budget, or produced a surprising result.
- A raw transcript is awaiting a reflection case under `logs/NNNN-slug.md`.

## Steps

1. **Read the transcript through the index, never whole.** Reading a whole transcript is prohibited. Run `uv run log-extract <transcript> --index` first, read the outline, then `uv run log-extract <transcript> --slice S012` only for the segments that matter. See `tools/log-extract.json`.
2. **Scan the retro categories** (from upstream `retro`, verbatim where they apply): navigation, automated checks, coding standards, global AGENTS.md, tool economy, no-ops, information access. Use each when its trigger fires: navigation when finding information took long; automated checks when a lint/typecheck/test could have caught the error or the repo has no guardrail; coding standards when review missed it (mechanical violation gets a deterministic check, judgement calls go to standards); global AGENTS.md when a steering file is large; tool economy when a call was expensive; no-ops when steering files are large and unwieldy; information access when crucial information was unavailable.
3. **Apply the model-profile dimension.** For every candidate, ask whether the failure is attributable to the model class: context size exceeded, parameter class too small for the instruction count, or vendor-specific tool-calling weakness. Look up the profile in `MODEL-PROFILES.md`; keep `unknown` where the file has no observation.
4. **Apply the instruction-budget dimension.** Ask whether the failure came from an overloaded steering file, and confirm with `uv run budget-check <path> --verbose` rather than by impression. Cite the subtraction test from `logs/instructions.md` when proposing a cut.
5. **Respect the two-stage context-pressure insight** from upstream `retro`: the implementation agent carries the most context pressure and the review agent the least, so standards belong to the reviewer, not the implementer.
6. **Order candidates by severity** and present them to the user before dispatching.
7. **Dispatch** each accepted candidate with the ordered rule in full, stopping at the first match:
   1. **Tool** — the correction is deterministic and mechanical (line counting, chunking, format validation, index building, threshold flagging). A model should never spend tokens judging arithmetic or repetition.
   2. **Skill** — the correction is a repeatable behavioural rule that applies across tasks, with no role, permission, or prohibition component.
   3. **Mode** — the correction needs a composite assembly: a role stance plus specific skills plus rules plus tool permissions plus prohibitions that only make sense together for one stage of work.
   4. **None** — single-instance, unverifiable, already covered, or unactionable. Log it, close the case, ship nothing.
8. **Write the case** at `logs/NNNN-slug.md` by copying `templates/reflection.md`, filling every front-matter key (`output:` records the dispatch verdict), and stating the acceptance checklist for the artifact chosen.

## Boundaries

- Never read a whole transcript; index then slice.
- Never guess a model profile field; leave it `unknown` per `MODEL-PROFILES.md`'s honesty rule.
- Never raise the budget ceiling to make an artifact fit; cut categories instead.
- Keep `.agents/skills/retro/SKILL.md` untouched (read-only vendor copy).
- If `log-extract` or `budget-check` is unavailable, stop and report the missing tool rather than reading the transcript or estimating by eye.

## References

- `.agents/skills/retro/SKILL.md` — upstream seed (read-only)
- `tools/log-extract.json`, `tools/budget-check.json` — commands and schemas
- `MODEL-PROFILES.md` — model-profile fields and honesty rule
- `templates/reflection.md` — the case schema
- `logs/instructions.md` — instruction ceiling and subtraction test
- `issues/tickets/017-dispatch-rule.md` — the dispatch rule in full
