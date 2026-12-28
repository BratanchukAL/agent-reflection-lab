---
name: eval-scenario-runner
description: Defines, replays, and interprets Markdown evaluation scenarios under `scenarios/` so a change to a skill or steering file is measured rather than assumed. Invoke when replaying a scenario, recording a run result, reading run results, or adding a new scenario to the corpus.
models: [deepseek-v4.1-flash]
origin: none
---

# eval-scenario-runner

For: running and interpreting evaluation scenarios under `scenarios/<id>.md`.
Not for: authoring a reflection case or a tool (dispatch fixes that need a deterministic check go to `tools/`).

## Purpose

For: the repeatable rule that treats each scenario as a control, records runs with their model profile, and rejects failures that are scenario defects rather than findings.
Not for: building automation; the format is adapter-ready, not driven by code (ticket 003).

## When to use

- A steering file or skill changed and the change needs a before/after measurement.
- A scenario at `scenarios/<id>.md` is to be replayed.
- A run result is to be recorded, or results across models are to be compared.
- A mined failure (`failure_class: instruction_overload` or `tool_economy`) needs a scenario.

## Steps

### Running a scenario

1. **Start from a clean session** — fresh chat for every run, so history does not distort the result.
2. **Paste the scenario's `Prompt` verbatim** and send no supplementary instructions beyond it.
3. **Treat the scenario as a control:** never edit `scenarios/<id>.md` between runs or during a baseline comparison.
4. **Answer each `Checks` checkbox yes/no** against the observed output and record it alongside the run; a reviewer reading the result must be able to verify each answer without judgement calls.
5. **Judge each `Failure signals` item** and record it when triggered; a triggered signal fails the scenario run.

### Recording a run

6. **Record the result in one of two places, consistently:** append a result block to the scenario file under a `## Results` heading, or write a case at `logs/NNNN-slug.md` when the run is being reflected on; a scenario file never records a reflection case and a case never duplicates the scenario prompt.
7. **Name the model profile in every result** with the `MODEL-PROFILES.md` key (for example `model_profile: deepseek-v4.1-flash`), so cross-model comparison is possible; a result without a profile is unusable.
8. **Record the harness, date, and yes/no answers** for every check; include the observed evidence path or segment so another reader can verify it.

### Interpreting results

9. **Establish the baseline first:** replay every scenario on an unmodified steering file or skill before measuring any change.
10. **A check that fails on the unmodified baseline is a broken scenario, not a finding.** Fix the scenario's prompt or checks; discard its result until the baseline passes.
11. **Compare only against the same model profile**, and report pass/fail counts per check rather than a single aggregate score; describe a change in instruction budget by pointing at `uv run budget-check <path> --verbose`.
12. **Attribute failures to the change, not to the model or harness, only when the baseline passed on the same profile.** Otherwise record the confounder in the result instead of a verdict.

### Adding a scenario

13. **Apply the mining rule from ticket 015:** a real failure of class `instruction_overload` or `tool_economy` earns a scenario for that exact task; do not add scenarios for aesthetic preferences or hypothetical failures.
14. **Copy `templates/scenario.md` to `scenarios/<id>.md`**, replace every angle-bracket value, and keep `id` matching the filename without extension.
15. **Write every check as an observable yes/no statement** containing the file and the fact to verify (for example "the new route is registered in the router file"); reject adjectives like "clean", "good", or "minimal" because they force a judgement call.
16. **Write the prompt so it names only the task**, never the expected checks or the rule under test; otherwise the scenario leaks its answer and stops being a control.

### Adapter-readiness

17. **Carry these constraints in every scenario's format** so a future LangGraph runner (ticket 003) can drive the corpus without rewriting it:
    - the `id` is stable and matches the filename (`scenarios/<id>.md`);
    - the front-matter names an explicit `model_profile` key from `MODEL-PROFILES.md`;
    - each check is a machine-checkable yes/no line in the `Checks` list, with no free-form qualitative wording;
    - the `Prompt` is a single verbatim text block that an adapter can send unmodified.
18. **Do not build automation.** No runner script, adapter, or parser is authored here; the format constraints are carried by prose and the scenario files only.

## Boundaries

- Never edit a scenario between baseline and comparison, and never edit the prompt to make a check pass.
- Never record a result without a `model_profile` key.
- Never trust a scenario whose baseline did not pass.
- Never add automation or a parser under `scenarios/`; that belongs to a future harness effort (ticket 019).
- Never hand-edit `issues/README.md`; it is generated.

## References

- `scenarios/` — the seeded scenario corpus
- `templates/scenario.md` — scenario schema to copy
- `MODEL-PROFILES.md` — profile keys for `model_profile` and interpretation
- `tools/budget-check.json` — command and flags for the measurement step
- `issues/tickets/015-scenario-sourcing.md` — seed tasks and mining rule
- `issues/tickets/003-hybrid-harness-adapter-ready.md` — adapter-readiness constraints
- `issues/tickets/029-author-eval-scenario-runner.md` — the ticket this skill resolves
- `skills/context-budget/SKILL.md` — subtraction test the scenarios support
