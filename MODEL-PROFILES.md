# Model Profiles

Authoritative record of how models behave in this lab (ticket 004). A skill's
`models:` front-matter line is a pointer into this file; this file is the data.

## Honesty rule

`unknown` is a valid value, never a guess. A field is filled only from an
observation that this repository actually produced, and every nontrivial claim
names the observation that produced it (transcript, segment, command output).
Marketing copy, model names, benchmark tables, and inference are not evidence.
`measured: true` means this repo has actually run the model; it says nothing
about the quality of that run, so unmeasured fields stay `unknown` even then.

`param_class` is relative, not a parameter count. Working boundary:

- `small` — local or single-GPU models, or hosted models that cannot carry a
  multi-step plan without heavy scaffolding.
- `mid` — hosted models that handle multi-step work but need explicit
  instruction structure.
- `frontier` — models that hold a large instruction set and a long multi-step
  plan without scaffolding, in a thinking mode.

The boundary is redrawn when a measurement contradicts it; until then it is a
labelling convention, not a claim about any model.

## deepseek-v4.1-flash

The model in use in the current harness (Zoo Code; model URI
`gpt://b1g5i8cqjog81lmbr0ju/deepseek-v4.1-flash/latest`).

- `vendor`: DeepSeek
- `param_class`: unknown
- `context_window`: unknown
- `instruction_ceiling`: unknown
- `tool_calling`: unknown — one logged session shows 84 tool calls and 1 failed
  tool result; the failure was a user interruption during a `new_task`
  delegation, not a malformed call. No degraded-mode failure observed yet, and
  one session is not a reliability measurement.
- `known_failure_modes`:
  - Runs into its own mode prohibitions instead of resolving them. In
    `logs/roo_task_dec-13-2026_2-44-15-pm.md` (segments S008–S019) the
    orchestrator was asked to execute a skill whose setup needs file reads and
    CLI; it reasoned at length about the conflict, tried `new_task`
    delegation, was interrupted by the user (S014 error, S016), then had to
    `switch_mode` to code (S019) to proceed. The skill was loaded correctly
    first (S003–S004); the failure is mode-fit, not instruction-following.
  - Tool-call deferral: reached for `new_task` (delegation) before checking
    that the user wanted the work done in-session.
- `measured`: true
- `notes`: Observations above come from one 23,227-line session transcript in
  `logs/` (a plan-execution run in a different repository) plus this repo's own
  authoring sessions. Harness overhead was not measured; `context_window` and
  `instruction_ceiling` need a controlled test (e.g. the subtraction test from
  `logs/instructions.md`) before they move off `unknown`.

## frontier-thinking-model (not yet run)

Placeholder for one frontier thinking model (OpenAI or Anthropic). Named only
when this repo actually runs one; an empty, labelled section is the correct
state until then (ticket 016).

- `vendor`: unknown
- `param_class`: unknown
- `context_window`: unknown
- `instruction_ceiling`: unknown
- `tool_calling`: unknown
- `known_failure_modes`: unknown
- `measured`: false
- `notes`: not yet run — no observations from this repo.

## local-small-model (not yet run)

Placeholder for one small/local model. Named only when this repo actually runs
one (ticket 016).

- `vendor`: unknown
- `param_class`: unknown
- `context_window`: unknown
- `instruction_ceiling`: unknown
- `tool_calling`: unknown
- `known_failure_modes`: unknown
- `measured`: false
- `notes`: not yet run — no observations from this repo.
