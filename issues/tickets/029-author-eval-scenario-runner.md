---
id: 029
title: Author eval-scenario-runner skill and seed corpus
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: [022, 024]
assignee: null
created: 2026-12-13
closed: null
---

## Question

Author `skills/eval-scenario-runner/SKILL.md` and seed the scenario corpus, so a change to a skill or steering file can be measured rather than assumed.

## Part 1 — the skill

Covers:

1. **Running a scenario** — start from a clean session, paste the scenario's `prompt` verbatim, record per-check pass/fail, and nothing else. A scenario is a control, so it must not be edited between runs.
2. **Recording a run** — where the result goes (a `logs/` case or a result block appended to the scenario file), with the model profile named so cross-model comparison is possible.
3. **Interpreting results** — a check that fails on an unmodified baseline is a broken scenario, not a finding. Establish the baseline first.
4. **Adding a scenario** — the mining rule from ticket 015: a real failure of class `instruction_overload` or `tool_economy` earns a scenario.
5. **Adapter-readiness** — state the constraints the format carries for a future automated runner (ticket 003): stable id, explicit model profile, machine-checkable checks. Do not build automation.

## Part 2 — the seed corpus

Create five scenarios under `scenarios/` (create the directory), each from `templates/scenario.md`, using the seed tasks from ticket 015:

1. `create-endpoint` — add a new endpoint or function in an existing module.
2. `write-test` — write a test for an existing function.
3. `fix-bug` — fix a reported bug in a component.
4. `refactor-module` — refactor without behaviour change.
5. `thread-config` — add a config option threaded through an existing path.

Each scenario's `checks` must be observable yes/no statements (e.g. "the new route is registered in the router file", "the test asserts the error path, not only the happy path"), not vague quality adjectives.

## Acceptance

- `skills/eval-scenario-runner/SKILL.md` exists and passes `budget-check`.
- Five scenario files exist under `scenarios/`, each conforming to `templates/scenario.md`.
- Every check in every scenario is answerable yes/no by a reviewer without judgement calls.
- The adapter-ready constraints are listed.
- No automation code is written.
