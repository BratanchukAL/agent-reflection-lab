---
id: 008
title: Tracker is local markdown
status: closed
type: decision
label: wayfinder:grilling
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: 2026-12-13
---

## Question

Where does the wayfinder map and its tickets physically live? No issue-tracker doc exists in this repository.

## Resolution

**Local-markdown tracker under `issues/`.**

- Map: `issues/wayfinder-map.md`, front-matter `label: wayfinder:map`.
- Tickets: `issues/tickets/NNN-slug.md`, front-matter carries `id`, `status`, `type`, `label`, `parent`, `blocked_by`, `assignee`.
- Index: `issues/README.md`, generated, never hand-edited.
- Blocking: `blocked_by: [NNN, ...]`, no native dependency UI available.
- Frontier query: `status: open` and `blocked_by` all closed and `assignee: null`.

Rejected:

- **GitHub Issues** — the repository has no evidence of a configured remote, and the map would be invisible to anyone reading the checkout.
- **Defer** — the map body can be written, but child tickets need stable ids to wire `blocked_by`, and ids without a home are just prose.

Trade-off accepted: no visual frontier rendering in a tracker UI; `issues/README.md` compensates by listing open tickets grouped by blocked/unblocked.
