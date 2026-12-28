---
id: 036
title: Refresh README after v0.1 artifacts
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

README's Roadmap and Directory map still mark `skills/`, `modes/`, `scenarios/`, worked case 0001, and tickets 025–031 as Planned / "does not exist yet", but those artifacts now exist and those tickets are closed. Rewrite the README so every artifact that exists is presented as done and every link/ticket state is accurate, keeping the README-as-single-entry-point property (a fresh reader can walk the loop from it alone).

Notes from ticket 032 verification (condition 4):

- Roadmap rows for tickets 025–029, 030, and 031 still say `Planned` / "does not exist yet" although the artifacts exist and those tickets are closed.
- Directory map repeats the stale notes (`skills/`, `modes/`, `scenarios/` "does not exist yet").
- Loop step 5 says the seed scenario corpus is planned (ticket 029) although five scenarios exist under `scenarios/`.

Acceptance:

- Every `skills/*/SKILL.md`, `modes/*/MODE.md`, `scenarios/*.md`, `templates/*`, `tools/*`, `MODEL-PROFILES.md`, `GLOSSARY.md`, `AGENTS.md`, and `logs/0001-mode-conflict-handoff.md` that exists is presented as shipped, not planned.
- Every ticket reference reflects its current status (025–031 closed).
- All Markdown links in `README.md` resolve.
- A fresh reader can state the five goals and walk the five loop steps from the README alone.

## Source material

- [`issues/tickets/032-verify-walkable-demo.md`](032-verify-walkable-demo.md) `## Resolution` defect 1 (condition 4 FAIL).
- [`README.md`](../../README.md) current Roadmap and Directory map.
