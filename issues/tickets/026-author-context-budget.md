---
id: 026
title: Author context-budget skill
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [021, 022]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
---

## Question

Extract the knowledge in `logs/instructions.md` into `skills/context-budget/SKILL.md`, so future analyses have the instruction-ceiling model available without re-reading the source article.

## Content to carry over

1. The ~150–200 instruction ceiling for frontier thinking models, and that the harness itself consumes a share of it (the ~50-instruction Claude Code floor).
2. Uniform decay: past the limit, all rules degrade together — the model does not simply drop the newest ones.
3. Smaller and non-thinking models decay far faster; do not hand them multi-step or plan-heavy work.
4. Peripheral bias: instructions at the very start and the very end of the context are weighted more heavily.
5. What counts as one instruction, with the article's four concrete examples.
6. The subtraction test: delete half the non-obvious instructions, replay the same tasks, keep the deletions that did not hurt.
7. Applicability discipline: keep universally applicable instructions in steering files; move task-specific material behind pointers (progressive disclosure).

## What the skill must add

- **Measure, do not estimate.** Route every budget claim through `tools/budget-check`, naming the exact command.
- **The authoring checklist** — a short ordered list an agent runs before adding a rule to a steering file: is it deterministic (make it a lint/tool instead), is it universally applicable, is a pointer cheaper than the content, does an existing rule already cover it.
- **The structurally wrong instruction** — code style and formatting rules belong to a formatter, not to a model. Name this as the most common budget waste.

## Constraints

- Do not copy the article's prose. Compress into rules.
- Do not cite the article as authority for per-vendor numbers; only the frontier-model ceiling and the harness floor are stated, both flagged as approximate with the measurement path given.
- Must pass `budget-check`; this skill is the most likely to bloat.

## Acceptance

- `skills/context-budget/SKILL.md` exists and passes `budget-check`.
- Every rule traced to a numbered section above.
- The subtraction test is stated as a procedure, with the measurement command.
- The authoring checklist is ordered and actionable, not descriptive.

## Resolution

Authored [`skills/context-budget/SKILL.md`](../../skills/context-budget/SKILL.md): the instruction-ceiling model extracted from `logs/instructions.md`, compressed into rules rather than copied as prose. Front-matter follows the skill template with `models: [deepseek-v4.1-flash, frontier-thinking-model, local-small-model]` and `origin: logs/instructions.md`.

The skill carries all seven numbered items from **Content to carry over**, each rule tagged with its source section number in parentheses, and adds the three required pieces:

- **Measure, do not estimate** — every budget claim routes through `uv run budget-check <path> --baseline 50 --verbose`, naming the exact command; the ceiling (~150–200) and harness floor (~50) are flagged approximate and tied to the tool as measurement path, never to the article as per-vendor authority.
- **The authoring checklist** — a four-step ordered test an agent runs before adding a rule: deterministic/mechanical → lint or tool; universally applicable → keep or route behind a pointer; pointer cheaper than content; already covered by an existing rule.
- **The structurally wrong instruction** — code style and formatting belong to a formatter, not a model, named as the most common budget waste.
- **The subtraction test** — stated as a five-step procedure (5–10 typical tasks, clean session per task, record hold/ignore, delete half the non-obvious rules and replay, keep deletions that did not hurt) with `uv run budget-check <path> --baseline 50` as its measurement command.

No per-vendor numbers are asserted; only the frontier ceiling and harness floor appear, marked approximate (constraint from ticket 005). Upstream `logs/instructions.md` is untouched.

`budget-check` evidence (`uv run budget-check skills/context-budget/SKILL.md`):

- ceiling 150, harness baseline 0: 25 instructions, total 25, headroom 125, verdict `ok`, tokens~1155.
- ceiling 150, harness baseline 50: 25 instructions, overhead 50, total 75, headroom 75, verdict `ok`, exit 0.
- `--verbose` lists exactly the 25 counted lines (2 description sentences + 19 numbered rules + 4 bullets).
