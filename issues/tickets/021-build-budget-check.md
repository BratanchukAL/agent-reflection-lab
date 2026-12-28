---
id: 021
title: Build tools/budget-check
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
---

## Question

Implement the checker decided in ticket 005, so instruction-budget claims are measurable rather than asserted.

## What to build

`tools/budget-check` — a single-file Python script, standard library only.

Inputs: a path to a `SKILL.md`, a mode file, or a directory of them.

Responsibilities:

1. **Count tokens** approximately (word/character heuristic is acceptable; document the heuristic in the script header so nobody mistakes it for a tokenizer).
2. **Count instruction-like units** — lines that are imperative rules: numbered list items, bullet items containing a modal or imperative verb, and front-matter `description` sentences. Document the counting heuristic; expose `--verbose` to list what was counted, which is what makes the number auditable.
3. **Add overhead** — a configurable harness baseline (default 50, documented as the Claude Code floor from `logs/instructions.md`) and an optional project `AGENTS.md` / `CLAUDE.md` path.
4. **Compare against a ceiling** — default 150, configurable with `--ceiling`, so no per-vendor number is baked in as truth (ticket 005 rejected that).
5. **Report** a table per file: instructions, overhead, total, headroom, verdict (`ok` / `near` / `over`), and the top contributing lines.

Exit code: 0 when all files are `ok` or `near`; 1 when any file is `over`. That makes it usable in a pre-commit hook later without changing the tool.

Explicitly out of scope: rewriting files, per-vendor threshold tables, semantic deduplication of instructions.

## Acceptance

- Flags a deliberately bloated 300-instruction fixture as `over`.
- Flags a lean 30-instruction fixture as `ok`.
- `--verbose` lists exactly the lines that produced the count.
- `--ceiling` changes the verdict without code edits.
- No third-party imports.

## Resolution

`tools/budget-check` is implemented: single-file Python, standard library only (`argparse`, `re`, `sys`, `pathlib`).

```
uv run python tools/budget-check <path> [--ceiling 150] [--baseline 50] [--agents AGENTS.md] [--verbose]
```

**Heuristics (documented in the script header).**

- **Tokens:** `chars // 4`, an estimate, not a tokenizer.
- **Instruction-like units:** numbered list items; bullet items with a modal verb (`must`, `should`, `shall`, `always`, `never`, `do not`, `don't`, `need to`, `required`, `prefer`, `ensure`) or an imperative first word; each sentence of the front-matter `description`. Fenced code blocks are ignored.
- **Overhead:** `--baseline` (default 50, the approximate Claude Code floor from `logs/instructions.md`) plus the counted instructions of `--agents PATH` when given.
- **Verdict:** `over` when `instructions + overhead > ceiling`; `near` when headroom is ≤ 20% of the ceiling; otherwise `ok`. Exit 1 if any file is `over`, 0 otherwise, 2 on usage errors.
- **Report:** per-file table (instructions, overhead, total, headroom, verdict, `tokens~`) plus top-5 contributing lines; `--verbose` lists every counted line.

**Acceptance evidence** (fixtures in `./tmp`, not committed):

- 300 numbered instructions → reported `over` (301 with the description sentence, total 351, exit 1).
- 30 numbered instructions → `ok` (31 counted, total 81, exit 0).
- `--verbose` lists exactly the 31 counted lines.
- `--ceiling 60` flips the lean fixture to `over` with no code edit (exit 1).
- `--agents AGENTS.md` adds 7 to overhead (57); directory input scans every `*.md` recursively.
- No third-party imports.
