---
id: 033
title: Generate issues README index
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

Write `issues/README.md` as a generated index of the tracker, since the local-markdown tracker has no UI. Per ticket 013 it is generated, never hand-edited, so it needs a generator or an explicit regeneration rule.

## Content required

1. **Frontier** — open tickets with `blocked_by` all closed, sorted by id, each with title, type, one-line question, and whether it is claimed.
2. **Blocked** — open tickets with unmet `blocked_by`, each showing what it waits on by *name*, not id.
3. **Closed** — one line per closed ticket: title, the one-line gist of its resolution, link.
4. **Header** — one line stating the map, the destination in a single sentence, and that the file is generated.

## Generation rule

Either a small `tools/issues-index` script that reads the ticket front-matter and rewrites the file, or — if a script is more machinery than the tracker justifies — a documented manual rule plus a `<!-- generated -->` header. Choose one and state which in the file itself; an index with an unclear maintenance contract rots within a week.

Note: if a script is chosen, it counts as tooling the task required, which is within the map's scope per the Q3 answer, but it should not be listed in the v0.1 inventory without a note.

## Acceptance

- `issues/README.md` exists with all three sections.
- Blocked entries name what blocks them.
- The generation rule is stated in the file.
- Regenerating produces identical output when nothing changed.

## Resolution

Chose the script option: `issues-index`, a stdlib-only module at `utils/src/agent_reflection_lab/issues_index.py`, wired as a `uv` console script in `pyproject.toml` alongside `log-extract` and `budget-check`.

**Regeneration command:** `uv run issues-index` (optional `--issues-dir`, default `issues`). It reads every `issues/tickets/*.md` front-matter block, derives the open/blocked/closed split from `blocked_by` status, and rewrites `issues/README.md` deterministically.

**Sections produced:** header (map link + one-sentence destination + generated notice naming the command), **Frontier** (open unblocked, sorted by id, with id, ticket link, type, claim state, one-line question), **Blocked** (open with unmet `blocked_by`, waits-on named by ticket title), **Closed** (one line per closed ticket: title, first-sentence gist of its `## Resolution`, link). The first line is the `<!-- generated: ... -->` marker.

**Evidence (2026-12-28):**

- `uv run issues-index` -> `Wrote issues\README.md: 35 tickets (2 open, 33 closed)` after closing this ticket (before closing: `3 open, 32 closed`); re-running produced identical bytes (`deterministic: True`, SHA-256 unchanged across two runs).
- Generated index lists 034 in Frontier (unclaimed), 035 in Blocked waiting on "Write GLOSSARY.md for the lab" (title, not id), and all 33 closed tickets with title, resolution gist, and link.
- `issues/README.md` was written only by the generator, not hand-edited.
