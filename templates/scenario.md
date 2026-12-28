---
# Copy to scenarios/<id>.md and replace every <angle-bracket> value.
id: <scenario-id>
model_profile: <key into MODEL-PROFILES.md>
objective: <one sentence: what capability this scenario measures>
---

# Scenario <id> — <objective>

For: one replayable evaluation task under `scenarios/<id>.md`.
Not for: a reflection case (`logs/NNNN-slug.md`) or a record of a run's result.

## Prompt

<exact task text to paste verbatim into a clean session>

## Setup

- <precondition>
- <precondition>

## Checks

- [ ] <observable criterion a reviewer can answer yes or no>
- [ ] <observable criterion a reviewer can answer yes or no>

## Failure signals

- <observable sign that the scenario failed>
