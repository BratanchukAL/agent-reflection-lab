---
id: 030
title: Author the four modes
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: [022]
assignee: null
created: 2026-12-13
closed: null
---

## Question

Author the four modes in `modes/` per the inventory in ticket 009, using `templates/mode-template/MODE.md`. Per the dispatch rule (ticket 017), a mode exists only where a composite assembly is genuinely required — so each mode must justify itself as more than a skill.

## Modes

1. **`modes/research/MODE.md`** — investigation stance. Responsibilities: search, read, report facts with citations to file:line, surface contradictions. Prohibitions: no implementation, no plan-writing, no guessing at unread code. Skills it loads: none required. Justification as a mode: it is defined as much by what it refuses to do as by what it does, and that refusal must be enforced across every action.

2. **`modes/architect/MODE.md`** — design stance. Responsibilities: interfaces, data shapes, step plans, ADRs, trade-off analysis. Prohibitions: no production code, no speculative abstraction, no effort estimates. Skills it loads: `writing-plans`, `codebase-design` (upstream, by name). Justification: role plus prohibitions plus a skill loadout.

3. **`modes/reviewer/MODE.md`** — review stance. Responsibilities: receive a diff, impose standards, flag defects by severity, check that tests assert behaviour. Prohibitions: no rewriting the implementation, no exploration of unrelated code, no style opinions a linter should own. Connections: per upstream `retro`'s implementation-vs-review insight, the reviewer has the least context pressure and therefore carries the standards. Justification: a stance plus enforced prohibitions plus a standards reference.

4. **`modes/debugger/MODE.md`** — failure stance. Responsibilities: reproduce, isolate, hypothesise, prove, then fix. Prohibitions: no fix without a reproduction, no shotgun changes across files, no "try this and see". Justification: an ordered discipline that is a mode because violating the order is the failure mode.

## Format

Each mode's front-matter: `name`, `description`, `skills` (list of names it loads), `tools` (what it may use), `prohibitions` (list). Body: stance, responsibilities, must-not, handoff (what state it passes to the next stage).

## Acceptance

- Four mode files exist under `modes/<name>/MODE.md`.
- Each has a non-empty `prohibitions` list and a one-line justification for being a mode rather than a skill.
- Each `skills` entry names a skill that actually exists (upstream count as existing).
- Each passes `budget-check` against the mode ceiling.
