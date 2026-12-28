---
id: 027
title: Author agent-md-authoring skill
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [022]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
---

## Question

Extract the knowledge in `logs/research_AGENTS.md` into `skills/agent-md-authoring/SKILL.md`, covering how to write a good CLAUDE.md / AGENTS.md steering file.

## Content to carry over

1. **Statelessness premise** — the agent knows nothing about the codebase at session start; the steering file is the only thing guaranteed to be present.
2. **WHAT / WHY / HOW** — the three questions the file must answer: stack and structure, purpose of each part, how to work here and how to verify.
3. **The relevance trap** — the harness wraps the file in a reminder that the context may be irrelevant, so an agent may discount it. Unrelated content increases the chance the whole file is ignored.
4. **Less is more** — a few dozen universally applicable lines beats a long catalogue; the ceiling and decay model from `skills/context-budget` applies.
5. **Progressive disclosure** — keep task-specific material in separate self-describing files and point at them, rather than inlining; prefer pointers to copies, because snippets go stale.
6. **Not a linter** — formatting and style rules go to deterministic tools, not to the model; a model as linter is slow and expensive.
7. **Do not auto-generate** — the autocontainment of `/init` output is a starting sketch, never the final file; this file affects every phase of work, so it is the highest-leverage text in the repo.

## What the skill must add

- **A review procedure** — given an existing `AGENTS.md` / `CLAUDE.md`, walk these checks in order: what is present that is not universally applicable, what is a rule a linter could enforce, what is a copy that should be a pointer, what is missing under WHAT/WHY/HOW, and what does `budget-check` say.
- **A navigation-pointer pattern** — the concrete form: a short list of files with a one-line description each, plus an instruction to read the relevant ones before starting.
- **A size signal** — connect the file's length to `budget-check` rather than to a fixed line count.

## Constraints

- Compress the source article into an actionable procedure; the skill is for editing a file, not for reading an essay.
- No duplication of `context-budget`'s ceiling rules — reference that skill instead.
- Must pass `budget-check`.

## Acceptance

- `skills/agent-md-authoring/SKILL.md` exists and passes `budget-check`.
- The five-check review procedure is present and ordered.
- The navigation-pointer pattern is shown concretely.
- `skills/context-budget` is referenced, not restated.

## Resolution

Authored [`skills/agent-md-authoring/SKILL.md`](../../skills/agent-md-authoring/SKILL.md): the CLAUDE.md/AGENTS.md authoring guidance extracted from `logs/research_AGENTS.md`, compressed into an actionable procedure rather than copied as an essay. Front-matter follows [`templates/skill-template/SKILL.md`](../../templates/skill-template/SKILL.md) with `models: [deepseek-v4.1-flash, frontier-thinking-model, local-small-model]` and `origin: logs/research_AGENTS.md`.

All seven **Content to carry over** items are present as numbered principles: statelessness premise, WHAT/WHY/HOW, the relevance trap, less is more (referencing `skills/context-budget/SKILL.md` instead of restating ceiling rules), progressive disclosure (with `agent_docs/` example files and pointer-over-copy), not a linter, and do not auto-generate.

The three required additions are present:

- **Review procedure** — the five ordered checks: universally applicable? → linter-enforceable? → copy instead of pointer? → WHAT/WHY/HOW gap? → `budget-check` verdict.
- **Navigation-pointer pattern** — concrete `## Where to look` list of files, a one-line description each, and an instruction to read the relevant ones before starting.
- **Size signal** — length is tied to `uv run budget-check <steering-file> --baseline 50 --verbose` headroom, not a fixed line count.

`skills/context-budget` is cited in references, principle 4, and both procedures; none of its ceiling/decay/subtraction rules are restated. English only (ticket 014).

`budget-check` evidence (`uv run budget-check skills/agent-md-authoring/SKILL.md`):

- ceiling 150, harness baseline 0: 23 instructions, total 23, headroom 127, verdict `ok`, tokens~1578.
- ceiling 150, harness baseline 50: 23 instructions, overhead 50, total 73, headroom 77, verdict `ok`, exit 0.
- `--verbose` lists 23 counted lines (2 description sentences + 7 principles + 5 review checks + 6 authoring steps + 3 boundary bullets).
