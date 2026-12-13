---
id: 035
title: Add repo AGENTS.md navigation pointer
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: [023, 034]
assignee: null
created: 2026-12-13
closed: null
---

## Question

The repository has no root steering file, so an agent working here starts blind: it does not know that `.agents/skills/` is vendor-owned, that `skills/` is output, that `logs/` holds raw transcripts that must never be read whole, or that the map lives under `issues/`.

Write a root `AGENTS.md` per the guidance in `skills/agent-md-authoring` — which is to say, short, universally applicable, and made of pointers rather than copies.

## Content

1. **What this repository is** — one or two lines, linking the README.
2. **The one hard rule** — never read a file in `logs/` whole; use `tools/log-extract --index` then `--slice`. This is the rule whose violation is most expensive.
3. **Directory boundaries** — `.agents/skills/` vendored and read-only; `skills/` lab output; `issues/` the tracker; `templates/` the fixed shapes. One line each.
4. **Where to look for what** — pointers to `GLOSSARY.md`, `MODEL-PROFILES.md`, `README.md`, and the map.
5. **How to check your work** — the `tools/budget-check` command, since every artifact in this repo has a budget.

## Constraints

- Target under ~30 lines. This file costs instruction budget on every session; it must be near-empty of specifics and free of anything that is not true for every task in this repo.
- No code snippets, no style rules, no lists of files that will go stale — pointers only.
- Must pass `budget-check` including its own overhead share.

## Acceptance

- `AGENTS.md` exists at repo root, under ~30 lines.
- It carries the logs rule and the directory boundaries.
- Every pointer resolves.
- `budget-check` reports `ok`.
