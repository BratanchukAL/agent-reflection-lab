---
name: context-budget
description: Teaches the instruction-budget ceiling and how to cut a steering file that exceeds it. Invoke before adding a rule to a steering file, or when an agent ignores rules and `budget-check` reports the file near or over.
models: [deepseek-v4.1-flash, frontier-thinking-model, local-small-model]
origin: logs/instructions.md
---

# context-budget

For: keeping steering files (skills, modes, AGENTS.md) inside the instruction ceiling and cutting what is over.
Not for: a mode (composite stance) or a tool (deterministic script); `budget-check` is the tool, this is the behavioural rule.

## Purpose

For: the repeatable rule that measures instruction load, applies the ceiling model, and removes rules that do not earn their place.
Not for: counting instructions by hand; that is what `tools/budget-check` exists for.

## When to use

- Before adding a rule to a steering file.
- When an agent ignores rules that previously worked.
- When `budget-check` reports `near` or `over`.

## Steps

1. **Measure, never estimate.** Run `uv run budget-check <path> --baseline 50 --verbose` and report the number, not an impression; ceiling defaults to 150, and `--baseline 50` adds the approximate Claude Code harness floor (1). Tag each finding with the source section number in parentheses, as this skill does.
2. **Read the ceiling.** About 150–200 instructions is the approximate limit for a frontier thinking model, and the harness itself already consumes a share of it, so the usable budget is smaller than the headline number (1).
3. **Expect uniform decay.** Past the limit all rules degrade together; the model does not simply drop the newest ones, so an old rule failing does not mean the file is fine (2).
4. **Scale by model class.** Smaller and non-thinking models decay far faster; do not hand them multi-step, plan-heavy steering files (3). Look the class up in `MODEL-PROFILES.md` rather than assuming it.
5. **Weight the edges.** Instructions at the very start and the very end of the context are weighted more heavily; place the rules that matter most there (4).
6. **Count one instruction correctly.** One concrete requirement, constraint, or behavioural rule is one instruction: `<this tool> instead of <that tool>`; `always run tests before replying`; `never use <type>`; `write comments in <language>` (5).
7. **Cut the structurally wrong instructions first.** Code-style and formatting rules belong to a formatter, not to a model; this is the most common budget waste, so delete them and configure the formatter instead.
8. **Move task-specific material behind pointers.** Keep universally applicable rules in steering files; replace task-specific content with a one-line pointer to the file that holds it — progressive disclosure (7).
9. **Run the authoring checklist before adding any rule**, stopping at the first "yes":
   1. Is it deterministic or mechanical? Make it a lint, formatter, linter config, or tool instead.
   2. Is it universally applicable to every task in this context? If not, route it behind a pointer (7).
   3. Is a pointer cheaper than the content? Prefer the pointer.
   4. Does an existing rule already cover it? Cite or merge it; do not add a duplicate.
10. **Run the subtraction test when the check reports `near` or `over`**, as a procedure with its own measurement command:
    1. Pick 5–10 typical tasks for the project.
    2. Replay each task in a clean session (fresh chat) so history does not distort the result.
    3. Record which rules hold and which are ignored; a previously working rule now ignored means the file is overloaded.
    4. Delete half of the non-obvious rules, replay the same tasks, and keep the deletions that did not hurt (6).
    5. Re-measure with `uv run budget-check <path> --baseline 50`.

## Boundaries

- Never cite the source article as authority for per-vendor numbers; only the frontier ceiling (~150–200) and the harness floor (~50) are stated, both approximate, with `budget-check` as the measurement path (1).
- Never raise `--ceiling` to make a file fit; cut instructions instead.
- Do not estimate counts by eye; if `budget-check` is unavailable, stop and report the missing tool.
- Do not copy the article's prose into steering files; compress into rules.

## References

- `logs/instructions.md` — source article (Russian, raw input): ceiling, decay, examples, subtraction test
- `tools/budget-check.json` — exact command and flags
- `MODEL-PROFILES.md` — `models:` profiles and the honesty rule
- `skills/session-retro/SKILL.md` — sibling skill; the instruction-budget dimension there calls this one
