---
name: agent-md-authoring
description: Guides authoring and reviewing a CLAUDE.md or AGENTS.md steering file for a codebase. Invoke when creating a root steering file, auditing an existing one, or trimming a steering file that an agent ignores.
models: [deepseek-v4.1-flash, frontier-thinking-model, local-small-model]
origin: logs/research_AGENTS.md
---

# agent-md-authoring

For: writing and auditing the root `AGENTS.md` / `CLAUDE.md` steering file so it onboards an agent to the codebase without wasting instruction budget.
Not for: a mode (composite stance) or a tool (deterministic script); `budget-check` is the tool, this is the behavioural rule.

## Purpose

For: the repeatable rule that keeps a steering file short, universally applicable, and pointed at detailed docs.
Not for: the instruction-ceiling model and subtraction test; those live in `skills/context-budget/SKILL.md` and are referenced, not restated.

## When to use

- A root steering file is being created or rewritten.
- An existing `AGENTS.md` / `CLAUDE.md` is being reviewed or trimmed.
- An agent ignores rules from a steering file.

## Principles

1. **Statelessness premise.** The agent knows nothing about the codebase at session start. The steering file is the only text guaranteed to be present in every conversation, so it must onboard the agent every time.
2. **WHAT / WHY / HOW.** The file answers three questions: WHAT (stack, project structure, map of the codebase, especially in a monorepo), WHY (purpose of the project and of each part), HOW (how to work here: the package manager, build, test, typecheck, and verification commands).
3. **The relevance trap.** The harness wraps the file in a reminder that the context "may or may not be relevant"; the agent may discount the whole file if it looks unrelated. The more non-universally-applicable content it contains, the more likely the entire file is ignored.
4. **Less is more.** A few dozen universally applicable lines beat a long catalogue of every command and convention; the ceiling, decay, and model-scaling rules live in `skills/context-budget/SKILL.md`.
5. **Progressive disclosure.** Keep task-specific material in separate self-describing files (for example `agent_docs/building_the_project.md`, `agent_docs/running_tests.md`, `agent_docs/code_conventions.md`, `agent_docs/service_architecture.md`, `agent_docs/database_schema.md`) and point at them from the steering file. Prefer pointers to copies: never inline code snippets that go stale; point to file:line instead.
6. **Not a linter.** Formatting, style, and lint rules go to deterministic tools (formatter, linter, hook, slash command), not to the model: a model as linter is slow, expensive, and adds noise to the context window. Existing code style is learned from the code itself.
7. **Do not auto-generate.** `/init` and autocontainment output is a starting sketch, never the final file. This file affects every phase of work, so it is the highest-leverage text in the repository; craft every line deliberately.

## Navigation-pointer pattern

In the steering file, replace inline detail with a short list of files, a one-line description each, and an instruction to read the relevant ones before starting:

```markdown
## Where to look

- `agent_docs/building_the_project.md` — build, dependencies, and local run
- `agent_docs/running_tests.md` — test commands and how to verify a change
- `agent_docs/code_conventions.md` — conventions the linter does not enforce
- `agent_docs/service_architecture.md` — components and their responsibilities

Read the files relevant to your task before starting; do not read the rest.
```

Point to authoritative `file:line` locations rather than copying code or commands. Optionally ask the agent to propose the files it would read before reading them.

## Review procedure

Given an existing `AGENTS.md` / `CLAUDE.md`, walk these five checks in order:

1. **Universally applicable?** List what is present that applies only to some tasks; that content is what triggers the relevance trap. Route it behind a pointer.
2. **Linter-enforceable?** List any rule a linter, formatter, or hook could enforce; move it to the deterministic tool and delete it from the file.
3. **Copy instead of pointer?** List code snippets, command dumps, or duplicated docs; replace each with a `file:line` pointer to the authoritative source.
4. **WHAT/WHY/HOW gap?** Check what is missing under WHAT (stack, structure, map), WHY (purpose of each part), HOW (how to build, test, typecheck, verify).
5. **Budget.** Measure, never estimate: run `uv run budget-check <steering-file> --baseline 50 --verbose` (or with `--agents <path>` when counting alongside a skill) and treat its verdict as the size signal — connect length to `budget-check` headroom, not to a fixed line count. When `near` or `over`, apply `skills/context-budget/SKILL.md`.

## Authoring procedure

1. Answer WHAT, WHY, and HOW first; write the shortest text that does.
2. Draft the navigation-pointer list for everything task-specific (see pattern above).
3. Add a short working-rules block (package manager, transcript/index convention, directory boundaries) and keep it universal.
4. Delete any style/formatting rule and configure the tool instead.
5. Run `uv run budget-check <steering-file> --baseline 50 --verbose`; if `near` or `over`, cut per `skills/context-budget/SKILL.md`.
6. Hand-review the result against the five-check procedure; never ship `/init` output unedited.

## Boundaries

- Never restate the ceiling, uniform-decay, or subtraction-test rules here; cite `skills/context-budget/SKILL.md`.
- Never ship auto-generated `/init` output as the final steering file.
- Never inline stale code snippets when a `file:line` pointer exists.
- Place formatting and lint rules in deterministic tools, not in the model's instruction set.
- If `budget-check` is unavailable, stop and report the missing tool rather than estimating size by eye.

## References

- `logs/research_AGENTS.md` — source article (read-only raw input)
- `skills/context-budget/SKILL.md` — instruction ceiling, decay, subtraction test
- `tools/budget-check.json` — exact command and flags
- `MODEL-PROFILES.md` — `models:` profiles and the honesty rule
- `skills/session-retro/SKILL.md` — sibling skill that may dispatch a case here
