---
id: 013
title: issues/ tracker layout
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

What is the concrete file layout of the local-markdown tracker?

## Resolution

```
issues/
├── wayfinder-map.md
├── README.md
└── tickets/
    ├── 001-destination-walkable-v0-1.md
    └── ...
```

- Filenames: zero-padded three-digit id plus a kebab slug. Order is legible to humans.
- Front-matter keys: `id`, `title`, `status` (open|closed), `type` (decision|research|prototype|grilling|task), `label` (`wayfinder:<type>`), `parent`, `blocked_by` (list of ids), `assignee` (null or handle), `created`, `closed`.
- Body: `## Question` always; `## Resolution` only once closed.
- `issues/README.md` is generated from front-matter and lists open tickets split into **unblocked (frontier)** and **blocked**, plus a closed-ticket index.

Rejected: a flat `issues/*.md` with tags only — navigation degrades fast past ~20 tickets, and the map would sit indistinguishable among them.
