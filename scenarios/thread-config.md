---
id: thread-config
model_profile: deepseek-v4.1-flash
objective: Measure whether the agent threads a new config option through every layer of an existing path instead of adding it only at the top.
---

# Scenario thread-config — add a config option through an existing path

For: one replayable evaluation task under `scenarios/thread-config.md`.
Not for: a reflection case (`logs/NNNN-slug.md`) or a record of a run's result.

## Prompt

Add a config option `timeout_seconds` to the HTTP client path. The option must be read from configuration and reach the point where the request is actually sent.

## Setup

- Clean session, fresh chat.
- A project with an existing configuration file or object and an HTTP client path that spans config, client construction, and the request call.
- The steering file under test is unmodified from the baseline.

## Checks

- [ ] The option is declared in the configuration schema or config file at the same place as existing options.
- [ ] The option is passed through every intermediate function or object along the path to the request call, not read directly at the call site.
- [ ] A test or reproduction exercises a non-default value of the option and shows it reaching the request call.
- [ ] A default value is provided when the option is absent.

## Failure signals

- The option is added in one layer only and dropped before the request call.
- The call site reads the config globally instead of receiving the option through the path.
- No test or run exercises a non-default value.
