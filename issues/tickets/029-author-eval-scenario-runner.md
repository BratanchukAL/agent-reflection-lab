---
id: 029
title: Author eval-scenario-runner skill and seed corpus
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [022, 024]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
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

## Resolution

Authored [`skills/eval-scenario-runner/SKILL.md`](skills/eval-scenario-runner/SKILL.md) from `templates/skill-template/SKILL.md` and seeded the scenario corpus under `scenarios/`. English only (ticket 014), no automation code written.

**Skill** — front-matter `name: eval-scenario-runner`, `models: [deepseek-v4.1-flash]`, `origin: none`. Body covers the five required areas:

1. **Running a scenario** — clean session, verbatim prompt, yes/no per check, scenario treated as an unedited control.
2. **Recording a run** — result block appended to the scenario file or a `logs/NNNN-slug.md` case, with the `MODEL-PROFILES.md` profile key named in every result for cross-model comparison.
3. **Interpreting results** — baseline first; a check that fails on the unmodified baseline is a broken scenario, not a finding; comparisons only within one model profile.
4. **Adding a scenario** — mining rule from ticket 015 (`instruction_overload` / `tool_economy` failures earn a scenario), copy `templates/scenario.md`, checks must be observable yes/no, prompt names only the task.
5. **Adapter-readiness** — constraints for a future LangGraph runner (ticket 003): stable `id` matching filename, explicit `model_profile` key, machine-checkable yes/no checks, single verbatim prompt block; automation explicitly not built.

**Seed corpus** — five scenarios from `templates/scenario.md`, matching the ticket 015 seed tasks:

1. [`scenarios/create-endpoint.md`](scenarios/create-endpoint.md) — add a new endpoint or function in an existing module.
2. [`scenarios/write-test.md`](scenarios/write-test.md) — write a test for an existing function.
3. [`scenarios/fix-bug.md`](scenarios/fix-bug.md) — fix a reported bug in a component.
4. [`scenarios/refactor-module.md`](scenarios/refactor-module.md) — refactor without behaviour change.
5. [`scenarios/thread-config.md`](scenarios/thread-config.md) — add a config option threaded through an existing path.

Each scenario has `id`, `model_profile: deepseek-v4.1-flash`, `objective` in front-matter, then `Prompt`, `Setup`, four yes/no `Checks` (observable file/state criteria, no quality adjectives), and `Failure signals`.

**Budget-check evidence** (`uv run budget-check skills/eval-scenario-runner/SKILL.md --verbose`):

- ceiling 150, harness baseline 0; instructions 25, overhead 0, total 25, headroom 125, verdict `ok`, tokens ~1441.
