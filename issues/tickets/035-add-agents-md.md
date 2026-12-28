---
id: 035
title: Add repo AGENTS.md navigation pointer
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [023, 034]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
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

## Resolution

Updated [`AGENTS.md`](../../AGENTS.md) at repo root per the ticket's Content list and `skills/agent-md-authoring`: 30 lines, pointers only, English.

- **What this repo is:** one-line purpose plus a link to [`README.md`](../../README.md).
- **Transcripts rule:** `logs/` is never read whole; run `uv run log-extract <transcript> --index` for the outline, then `--slice S012` for one segment.
- **Directory boundaries:** `.agents/skills/` vendor read-only, `skills/`/`modes/`/`templates/` lab output, `issues/` local tracker (generated `issues/README.md`, never hand-edited), `logs/` raw inputs, `tools/` schemas, `utils/src/` Python via `uv`.
- **Where to look:** pointers to [`README.md`](../../README.md), [`GLOSSARY.md`](../../GLOSSARY.md), [`MODEL-PROFILES.md`](../../MODEL-PROFILES.md), [`issues/wayfinder-map.md`](../../issues/wayfinder-map.md).
- **How to check work:** `uv run budget-check <file>` plus `uv` and English-artifact rules.

**Evidence (2026-12-28):**

- `uv run budget-check AGENTS.md --baseline 50 --verbose` → `AGENTS.md — ok (total 56, headroom 94, ceiling 150)`, 6 counted instructions, harness baseline 50.
- `AGENTS.md` is 30 lines; every pointer resolves to an existing file at repo root or under `issues/`.
