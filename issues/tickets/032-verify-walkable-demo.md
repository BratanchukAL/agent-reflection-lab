---
id: 032
title: Verify the walkable demo
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: [019, 021, 022, 023, 024, 025, 026, 027, 028, 029, 030, 031]
assignee: null
created: 2026-12-13
closed: null
---

## Question

This is the map's acceptance gate, per ticket 018. Verify the four conditions and record the evidence. If any fails, the map stays open and the failure becomes a new ticket rather than a footnote.

## The four conditions

1. **Inventory complete** — every artifact in ticket 009 exists and is committed: five skills, four modes, four templates, two tools, `MODEL-PROFILES.md`, rewritten README, case 0001.
2. **The loop is demonstrated** — `logs/0001-*` shows raw transcript in, extraction, classification, dispatch, artifact out, checklist, replay. Read it as a stranger would and note every point where you had to guess.
3. **Budget is honest** — run `tools/budget-check` over every skill and mode. Record each verdict. Any `over` must carry a written reason for acceptance, or the offending file gets trimmed.
4. **README alone suffices** — hand the repository to someone with no context (this can be a fresh agent session with only the README, not this ticket) and ask for the five loop steps and the five goals. Record what came back.

## Deliverable

A verification section appended to this ticket's resolution: each condition, pass or fail, the evidence, and every gap discovered. Gaps that are in scope become new tickets with `blocked_by` pointing at this one; gaps beyond the destination go into the map's **Out of scope** section.

## Rule

Do not mark this closed because the files exist. The gate is reproduction by a stranger, and that is the only thing this ticket checks.
