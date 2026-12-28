---
id: 030
title: Author the four modes
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [022]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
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

## Resolution

Authored all four modes under `modes/` per the ticket 009 inventory and [`templates/mode-template/MODE.md`](../../templates/mode-template/MODE.md), English only (ticket 014), each with front-matter `name`, `description`, `skills`, `tools`, `prohibitions`, and body sections stance (with one-line "Why a mode, not a skill"), responsibilities, must-not, handoff:

- [`modes/research/MODE.md`](../../modes/research/MODE.md) — investigation stance: search, read, report facts with `file:line` citations, surface contradictions. `skills: []`, `tools: [read_file, list_files, search_files, codebase_search]`, prohibitions: no implementation, no plan-writing, no guessing at unread code. Justification: the stance is defined as much by what it refuses as by what it does, and the refusal must hold across every action.
- [`modes/architect/MODE.md`](../../modes/architect/MODE.md) — design stance: interfaces, data shapes, ordered step plans, ADRs, trade-offs. `skills: [writing-plans, codebase-design]` (both exist upstream in `.agents/skills/`), `tools: [read_file, list_files, search_files, codebase_search]`, prohibitions: no production code, no speculative abstraction, no effort estimates. Justification: role + prohibitions + skill loadout.
- [`modes/reviewer/MODE.md`](../../modes/reviewer/MODE.md) — review stance: receives a diff, imposes standards, flags defects by severity, checks tests assert behaviour. `skills: []`, `tools: [read_file, list_files, search_files, codebase_search]`, prohibitions: no rewriting the implementation, no exploring unrelated code, no style opinions a linter should own. Carries the implementation-vs-review context-pressure insight from upstream `.agents/skills/retro/SKILL.md` (reviewer has least context pressure, so carries the standards). Justification: a stance plus enforced prohibitions plus a standards reference.
- [`modes/debugger/MODE.md`](../../modes/debugger/MODE.md) — failure stance: reproduce, isolate, hypothesise, prove, then fix. `skills: []`, `tools: [read_file, list_files, search_files, codebase_search, execute_command]`, prohibitions: no fix without a reproduction, no shotgun changes across files, no "try this and see". Justification: the ordered discipline is the mode because violating the order is the failure mode.

`budget-check` evidence (`uv run budget-check modes/<name>/MODE.md --verbose`, defaults: ceiling 150, baseline 0):

- `modes/research/MODE.md`: 6 instructions, total 6, headroom 144, verdict `ok`, tokens~450, exit 0.
- `modes/architect/MODE.md`: 6 instructions, total 6, headroom 144, verdict `ok`, tokens~453, exit 0.
- `modes/reviewer/MODE.md`: 7 instructions, total 7, headroom 143, verdict `ok`, tokens~512, exit 0.
- `modes/debugger/MODE.md`: 5 instructions, total 5, headroom 145, verdict `ok`, tokens~412, exit 0.

Also checked against harness baseline 50 (`uv run budget-check modes --baseline 50`): totals 56, 56, 57, 55; headroom 94, 94, 93, 95; all verdict `ok`, exit 0.
