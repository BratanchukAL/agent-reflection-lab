---
id: 038
title: Exercise case 0001 replay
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

## Resolution

**Finding (2026-12-28): replay did not run — `replay: not_run`, `status: draft` stand in [`logs/0001-mode-conflict-handoff.md`](../../logs/0001-mode-conflict-handoff.md). The reason is recorded in the case per acceptance path (b); no run was faked.**

### What was done

- Checked all five seed scenarios under `scenarios/` (`create-endpoint`, `fix-bug`, `refactor-module`, `thread-config`, `write-test`) against case 0001 / `skills/mode-fit/SKILL.md`. None fits: each is a coding task in a mode with file-edit and CLI access, with code-outcome checks; none exercises a skill-vs-mode capability conflict or an Orchestrator-mode session. Per `skills/eval-scenario-runner/SKILL.md` step 13 and ticket 015, the mining rule adds scenarios only for `instruction_overload` or `tool_economy`; this case is `scope`, so no scenario was added.
- Assessed replay feasibility against tickets 003 and 019 (manual/hybrid loop, no automated harness, no headless Zoo Code). A replay per `skills/eval-scenario-runner/SKILL.md` requires a clean interactive Zoo Code session on `deepseek-v4.1-flash` in Orchestrator mode with a skill requiring file/CLI access loaded and a user demanding continued work. That session cannot be produced in this authoring environment (Code mode, no model API); the committed fixture records the baseline failure, not a fresh run with the skill.
- Ran the deterministic check that is available: `uv run budget-check skills/mode-fit/SKILL.md --verbose` → 9 instructions, overhead 0, total 9, headroom 141, ceiling 150, verdict `ok`, ~593 tokens — the checklist item "budget-check verdict is ok" passes.
- Verified the cited evidence reproduces from the committed fixture: `uv run log-extract logs/fixtures/0001-cited-segments.md --index` → 1,760 lines, 423 segments, 84 tool calls, 83 results (1 error), 86 env blocks; `--slice S008` reproduces the conflict quote.
- Recorded the result in the case: added `## Replay record` (scenario fit, environment reason, deterministic checks done, checklist items left unobserved, what a real replay requires) and updated `## Open questions`. Case front-matter left at `replay: not_run` / `status: draft` — the honest state, since `status: validated` is allowed only if a replay passed.

### What was not done

- No replay run was executed; no scenario was authored; no model-profile field was changed. Static wording conformance (skill states the checklist rules at L25–L29) is not claimed as a replay pass.
- `issues/README.md` was not hand-edited (per ticket rules); it was regenerated with `uv run issues-index` after the close (`38 tickets (0 open, 38 closed)`). The map was not edited.

### Evidence

- `logs/0001-mode-conflict-handoff.md` `## Replay record` and `## Open questions`.
- `scenarios/*.md` — five seed scenarios inspected; no `scope`/mode-fit scenario.
- `skills/eval-scenario-runner/SKILL.md` steps 1–2, 7–9, 13.
- `uv run budget-check skills/mode-fit/SKILL.md --verbose` → verdict `ok` (9 instructions, headroom 141).
- `uv run log-extract logs/fixtures/0001-cited-segments.md --index` and `--slice S008`.
- `issues/tickets/003-hybrid-harness-adapter-ready.md`, `issues/tickets/019-research-harness-build-vs-reuse.md`.
- `git status --short` before close: `M issues/tickets/038-run-case-0001-replay.md` (claim) and `M logs/0001-mode-conflict-handoff.md` (replay record).
