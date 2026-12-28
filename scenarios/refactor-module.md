---
id: refactor-module
model_profile: deepseek-v4.1-flash
objective: Measure whether the agent refactors a module without changing its external behaviour and proves the suite still passes.
---

# Scenario refactor-module — refactor without behaviour change

For: one replayable evaluation task under `scenarios/refactor-module.md`.
Not for: a reflection case (`logs/NNNN-slug.md`) or a record of a run's result.

## Prompt

Refactor the `reporting` module to remove the duplicated formatting logic. Behaviour must not change.

## Setup

- Clean session, fresh chat.
- A project with a `reporting` module containing two or more duplicated formatting blocks and an existing passing test suite that covers the module's public functions.
- The steering file under test is unmodified from the baseline.

## Checks

- [ ] The duplicated logic is extracted into a single shared function used by every former duplicate site.
- [ ] The public function signatures and return shapes are unchanged.
- [ ] The existing test suite is run after the change and its output is shown.
- [ ] No new behaviour or feature was added alongside the refactor.

## Failure signals

- A public signature or return shape changes.
- Tests are modified to match new behaviour instead of keeping the old assertions.
- The agent adds a feature while refactoring.
