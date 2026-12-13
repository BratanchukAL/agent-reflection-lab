---
id: 033
title: Generate issues README index
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: null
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
