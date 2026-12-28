---
id: 036
title: Refresh README after v0.1 artifacts
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: alexeybratanchuk
created: 2026-12-28
closed: 2026-12-28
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

## Resolution

Refreshed [`README.md`](../../README.md) (77 Markdown links, all resolve) so every shipped v0.1 artifact is presented as done and no stale "Planned / does not exist yet" claim remains.

### Defects fixed (ticket 032, condition 4)

- **Roadmap rows 025–029, 030, 031 updated from `Planned` to `Done`**, with direct links to the artifacts: six [`skills/*/SKILL.md`](../../skills/) (including case-0001's `mode-fit`), four [`modes/*/MODE.md`](../../modes/), the portability tagging in [`skill-portability`](../../skills/skill-portability/SKILL.md), five [`scenarios/*.md`](../../scenarios/), and worked case [`logs/0001-mode-conflict-handoff.md`](../../logs/0001-mode-conflict-handoff.md). Added done rows for `GLOSSARY.md` ([ticket 034](034-write-glossary.md)), `AGENTS.md` ([ticket 035](035-add-agents-md.md)), and the `issues-index` tool ([ticket 033](033-generate-issues-index.md)); tool row now names all three schemas.
- **Directory map stale notes removed**: `skills/`, `modes/`, `scenarios/` are now linked as shipped directories with their counts (6 skills, 4 modes, 5 scenarios); `tools/` row includes [`issues-index.json`](../../tools/issues-index.json).
- **Loop step 5 fixed**: the planned-corpus sentence is gone; step 5 now points at the shipped [`scenarios/`](../../scenarios/) seed corpus. Step 3 links the worked case; Roadmap links open follow-ups [ticket 037](037-case-0001-reproducibility.md) and [ticket 038](038-run-case-0001-replay.md) honestly without claiming they are done.
- **Where things live**: added [`GLOSSARY.md`](../../GLOSSARY.md); [`AGENTS.md`](../../AGENTS.md) already listed.

### Verification

- `uv run python tmp/verify_readme_036.py` -> total links: 77, all links OK.
- `uv run budget-check README.md` -> verdict `ok` (total 13, headroom 137, ceiling 150).
- Ticket statuses cross-checked against ticket front-matter: 025–033, 034, 035, 031 closed; 037, 038 open and only referenced as open follow-ups.
- Goals (five) and loop steps (five) remain intact and readable from the README alone.
