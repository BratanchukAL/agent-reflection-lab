---
id: 038
title: Exercise case 0001 replay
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

Case 0001 records `replay: not_run` and `status: draft`; the lab's loop includes measuring the dispatched artifact via a scenario/replay (`skills/eval-scenario-runner/SKILL.md`). Run the replay for `skills/mode-fit/SKILL.md` against case 0001 / a relevant scenario per the scenario runner, record the outcome in the case file (`replay:`, `status:`), and update the case resolution honestly (pass/fail, what was observed). If replay is genuinely impossible in this environment, record the precise reason in the case and close with that finding rather than faking a run.

Notes:

- Case 0001's open questions note the skill has no scenario analogue in the seed corpus (`scenarios/`); a replay would need a Zoo Code session in Orchestrator mode loading a skill that asks for file/CLI access, with a user who demands continued work rather than delegation.
- The replay artifact may require adding a scenario for the `scope`/mode-fit failure class if none exists.

Acceptance:

- Either (a) a replay run is executed per `skills/eval-scenario-runner/SKILL.md` and its outcome recorded in `logs/0001-mode-conflict-handoff.md` (`replay:` and `status:` updated, resolution notes what was observed), or (b) a precise, honest reason why replay is impossible in this environment is recorded in the case, and the case closes with that finding.
- `status` in the case front-matter reflects reality (`validated` only if replay passed; otherwise the honest state).
- The replay record names the scenario used (or why no scenario fits).

## Source material

- [`issues/tickets/032-verify-walkable-demo.md`](032-verify-walkable-demo.md) `## Resolution` defect 3.
- [`logs/0001-mode-conflict-handoff.md`](../../logs/0001-mode-conflict-handoff.md) `## Open questions` and front-matter.
- [`skills/eval-scenario-runner/SKILL.md`](../../skills/eval-scenario-runner/SKILL.md).
- [`skills/mode-fit/SKILL.md`](../../skills/mode-fit/SKILL.md).
