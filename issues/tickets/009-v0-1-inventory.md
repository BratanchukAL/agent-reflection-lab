---
id: 009
title: v0.1 deliverable inventory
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

What exactly ships in v0.1?

## Resolution

**Accepted as proposed, with one addition: a worked case.**

### Skills (`skills/`)

1. `session-retro` — derived from upstream `retro`, extended per ticket 006.
2. `context-budget` — instruction ceiling and subtraction test, from `logs/instructions.md`.
3. `agent-md-authoring` — CLAUDE.md/AGENTS.md authoring guidance, from `logs/research_AGENTS.md`.
4. `eval-scenario-runner` — how to define and replay a scenario playbook.
5. `skill-portability` — how to tag a skill against model profiles.

### Modes (`modes/`)

6. `research` — investigation stance: search, read, report facts, no implementation.
7. `architect` — design stance: interfaces, plans, ADRs, no production code.
8. `reviewer` — review stance: receives a diff, imposes standards, no exploration.
9. `debugger` — failure stance: reproduce, isolate, hypothesise, prove.

### Templates (`templates/`)

10. `reflection.md` — the case schema from ticket 007, as a fill-in file.
11. `skill-template/` — `SKILL.md` plus front-matter scaffold.
12. `mode-template/` — mode body scaffold.
13. `scenario.md` — evaluation playbook scaffold.

### Tools (`tools/`)

14. `budget-check` — instruction and token accounting per ticket 005.
15. `log-extract` — mechanical transcript chunking and indexing per ticket 020.

### Plus

16. Rewritten `README.md`: Goals, Roadmap, directory map, how-to-walk-the-loop.
17. `MODEL-PROFILES.md` at repo root.
18. One worked case `logs/0001-*` produced end-to-end.

Anything beyond this list belongs in **Not yet specified**, not in v0.1.
