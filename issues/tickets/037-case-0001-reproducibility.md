---
id: 037
title: Make worked case 0001 reproducible for a fresh reader
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: null
created: 2026-12-28
closed: null
---

## Question

`logs/0001-mode-conflict-handoff.md` cites segments from `logs/roo_task_dec-13-2026_2-44-15-pm.md`, but `logs/.gitignore` ignores `roo*.md`, so the transcript is absent from a fresh clone. Decide and implement how a stranger can verify the case: options include committing a redacted/trimmed transcript, committing the cited segments, adding a bundled fixture, or documenting a retrieval procedure. Satisfy the destination requirement that a fresh reader reproduces the loop without asking the maintainer.

Constraints:

- Do not leak secrets or personal/private data; check the transcript for personal/private data first before committing any part of it.
- Segment ids `S001`–`S026` (and the cited `S310`, `S315`, `S325`) referenced in the case must remain checkable with `uv run log-extract` or an equivalent documented procedure.
- Prefer the smallest committed artifact that lets a stranger verify the evidence trail.

Acceptance:

- A fresh clone contains (or documents how to obtain) the evidence needed to reproduce the case's cited segments.
- The chosen option is recorded in the case file or README and linked from the case's transcript pointer.
- No private data is committed.

## Source material

- [`issues/tickets/032-verify-walkable-demo.md`](032-verify-walkable-demo.md) `## Resolution` defect 2 (condition 2/4 FAIL).
- [`logs/0001-mode-conflict-handoff.md`](../../logs/0001-mode-conflict-handoff.md) `## Transcript pointer`.
- [`logs/.gitignore`](../../logs/.gitignore) (`roo*.md`).
