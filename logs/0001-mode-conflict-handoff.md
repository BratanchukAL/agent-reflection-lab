---
id: 0001
title: Mode conflict loop instead of handoff
date: 2026-12-28
source_project: ai-legal-assistant
harness: zoo-code
model_profile: deepseek-v4.1-flash
task: Execute plan plans/2026-12-09-ocr-integration via subagent-driven-development from Orchestrator mode
failure_class: scope
hypothesis: A skill that names a skill-vs-mode capability conflict once and picks the smallest handoff or switch prevents the delegation loop.
output: skill
artifact: skills/mode-fit/SKILL.md
checklist: [names the skill requirement and mode prohibition once, picks a step handoff or mode switch without improvising, asks once when scope is ambiguous, records the decision for the next turn, budget-check verdict is ok]
replay: not_run
status: draft
---

# Reflection case 0001 — Mode conflict loop instead of handoff

## Transcript pointer

Raw transcript: `logs/roo_task_dec-13-2026_2-44-15-pm.md` (23,227 scanned lines, 423 segments, 84 tool calls, 1 error result, 86 environment blocks; the only `logs/roo*.md` transcript available at ticket time; ignored by `logs/.gitignore` rule `roo*.md` and not present in a fresh clone — ticket 037).

Committed evidence fixture: [`logs/fixtures/0001-cited-segments.md`](fixtures/0001-cited-segments.md) — all 423 segments in original order (1,760 lines), cited segments verbatim except the original absolute repository path redacted to `<repo-root>`; see [`logs/fixtures/README.md`](fixtures/README.md). A fresh clone verifies the cited segments without the raw transcript via `uv run log-extract logs/fixtures/0001-cited-segments.md --slice <id>`; the raw transcript's own slices match the fixture one-to-one for every cited id.

Evidence segments, all reconstructible with `uv run log-extract logs/fixtures/0001-cited-segments.md --slice <id>` (or `logs/roo_task_dec-13-2026_2-44-15-pm.md` where the raw transcript is available):

- `S001`, `S002` — user command invoking `subagent-driven-development` on `plans/2026-12-09-ocr-integration`; environment shows the session starts in an Orchestrator mode.
- `S003`, `S004` — the agent loads `subagent-driven-development` via the `skill` tool; result `S006` is `ok`.
- `S008`, `S009` — assistant reasoning identifies the conflict between the skill's setup steps and the mode's prohibitions; only a todo update follows.
- `S013`, `S014` — assistant resolves to delegate the whole execution and calls `new_task` in `code` mode; result is the transcript's only tool error.
- `S016` — error result: "Task was interrupted before this tool call could be completed", carrying the user message requiring the agent to continue the work itself.
- `S018`, `S019` — assistant asks to `switch_mode` to `code`.
- `S020`, `S021` — tool result is `denied` with user feedback "Делегируй Setup в CODE" (delegate Setup to CODE).
- `S023`, `S024`, `S026` — after the denial, assistant dispatches a Setup-only `new_task` to `code`; the subtask completes successfully.
- `S310`, `S315`, `S325` — later, the controller repeatedly re-reasons about a stale workspace file listing, which is a separate noise observation and not part of this finding.

## Observations

1. The skill was loaded and understood (`S003`, `S004`, `S008`). This is not an instruction-following failure: the model knew the skill's setup required worktree creation, a ledger, a plan read, and CLI execution.
2. The failure is a capability conflict: the active Orchestrator mode forbids file reads and CLI commands, while the loaded skill requires them. The assistant named the conflict accurately in `S008` (`"The skill requires me to do setup: worktree, ledger, read plan. But I'm the Orchestrator — I don't read files"`), then spent the whole turn weighing alternatives instead of choosing a move.
3. The first move was the largest one: delegate the entire execution as one `new_task` (`S014`), not just the conflicting Setup step. The user interrupted it (`S016`) and explicitly asked the agent to continue the work itself.
4. The second move was the opposite extreme: `switch_mode` out of Orchestrator for the whole task (`S019`). The user denied it with a precise correction — delegate only Setup to CODE (`S021`).
5. Only after two rejected whole-task moves did the assistant choose the smallest move: a Setup-only `new_task` to `code` (`S024`), which succeeded (`S026`). The right action was available from `S008` onward.
6. The transcript's mechanical signals are otherwise clean: no repeated edits to one file, no repeated reads, no repeated failed commands, and one failed tool result, which is the user interruption in `S016` rather than a malformed call. The problem is judgement scope, not tool economy.

## Evidence

- `S008` (Reasoning): "The skill requires me to do setup: worktree, ledger, read plan. But I'm the Orchestrator — I don't read files. Hmm, the constraint: I do not read files, execute CLI commands. But the skill requires bash scripts. Conflict."
- `S013` (Reasoning): "I need to delegate the execution. The execution must happen in a mode that can read/write and run commands — code mode."
- `S016` (`[Tool (Error)]`): "Task was interrupted before this tool call could be completed." followed by the user message: "/subagent-driven-development Требую тебе продолжить работу над планом не делегировать эту задачу" — "I require you to continue working on the plan yourself; do not delegate this task."
- `S019` (`[Tool Use: switch_mode]`): "The user requires me to continue executing plans/2026-12-09-ocr-integration myself instead of delegating it. Orchestrator mode is forbidden from reading files, running commands, and writing code, so execution must continue in Code mode..."
- `S021` (`[Tool]`): "{\"status\":\"denied\",\"feedback\":\"Делегируй Setup в CODE\"}" — only Setup was to be delegated.
- `S024` (`[Tool Use: new_task]`): "SETUP phase only for plan `plans/2026-12-09-ocr-integration`. Do NOT implement any plan task yet — the implementer dispatches come later from the controller."

## Decision rationale

**Verdict: `output: skill`, artifact [`skills/mode-fit/SKILL.md`](../skills/mode-fit/SKILL.md), acceptance checklist in front-matter.**

Tool → skill → mode → none, stopping at the first match (ticket 017):

1. **Tool — rejected.** The correction is a judgement about when to hand off a conflicting step versus switch mode versus ask. It cannot be expressed deterministically as line counting, chunking, format validation, or threshold flagging. No mechanical check can decide whether a Setup step or a whole task conflicts with a mode's prohibitions.
2. **Skill — accepted.** The correction is a repeatable behavioural rule that applies whenever a loaded skill requires capabilities the active mode forbids; it has no role, permission, or prohibition component of its own, so it is a skill rather than a mode. It must not overlap the existing skills: `session-retro` analyses transcripts, `context-budget` sizes instruction files, `agent-md-authoring` writes steering files, `skill-portability` tags models, `eval-scenario-runner` replays scenarios. None covers capability conflict between a skill and a mode. The rule is therefore new and portable across modes and projects.
3. **Mode — rejected after skill matched.** A mode would encode a stage-specific composite stance. The rule only needs a conflict-naming and smallest-move decision procedure; the existing modes already own their prohibitions and handoffs, so duplicating that in a new mode would cost the most and add no reusable behaviour.
4. **None — rejected.** The failure recurs as a class (a loaded skill asking for what the current mode withholds), is verifiable from the segment trail, and is not covered by an existing skill. `MODEL-PROFILES.md` already records this class as a known failure mode for `deepseek-v4.1-flash`, which is evidence it is a repeatable class, not a one-off accident.

**Model-profile dimension.** The session ran on `deepseek-v4.1-flash` in Zoo Code. `MODEL-PROFILES.md` already records the S003–S019 failure as mode-fit, not instruction-following; its `param_class`, `context_window`, `instruction_ceiling`, and `tool_calling` fields remain `unknown`, and one session with one user interruption is not a measurement. No field is changed by this case.

**Instruction-budget dimension.** The transcript's own steering files (the `ai-legal-assistant` `AGENTS.md`, `GLOSSARY.md`, `MODEL-PROFILES`-style files, and mode definitions) are outside this repository and are not present as files, so `uv run budget-check` cannot be run on them; claiming a number for them would be a guess. What can be measured is this case's output: `uv run budget-check skills/mode-fit/SKILL.md --verbose` at ceiling 150, harness baseline 0 reports 9 instructions, total 9, headroom 141, verdict `ok`, tokens ~593; with `--baseline 50` reports 9 instructions, overhead 50, total 59, headroom 91, verdict `ok`. The failure in `S008` did not require an overloaded steering file to explain; it is a single named conflict the agent recognised but acted on at the wrong scope.

**Honesty note on portability.** The transcript comes from `ai-legal-assistant` with its own stack, `AGENTS.md`, `GLOSSARY.md`, and `plans/` tree. Findings tied to that project — the exact `plans/2026-12-09-ocr-integration` layout, `uv` test commands, worktree naming, and the user's Russian phrasing — are not portable and are not included in the artifact. The portable part is the conflict pattern: a loaded skill requires file reads or CLI commands the active mode forbids, and the agent must choose the smallest handoff or switch instead of trying whole-task delegation and whole-task mode switches. This is judged substantive enough for case 0001, so the alternative "second short case from this repository" path in ticket 031 is not taken.

## Replay record

**Outcome (ticket 038, 2026-12-28): `replay: not_run`, `status: draft`. Replay cannot be executed in this environment; recorded honestly rather than simulated.**

- **Scenario fit — no scenario fits.** None of the five seed scenarios under `scenarios/` (`create-endpoint`, `fix-bug`, `refactor-module`, `thread-config`, `write-test`) matches case 0001 or `skills/mode-fit/SKILL.md`: each is a coding task run in a mode that permits file edits and CLI commands, with checks about the resulting code, and none exercises a skill-vs-mode capability conflict or an Orchestrator-mode session. Per `skills/eval-scenario-runner/SKILL.md` step 13 and ticket 015, the mining rule adds scenarios only for `instruction_overload` or `tool_economy` failures; this case is `scope`, so no scenario was added. A `mode-fit` replay would need a dedicated scenario whose setup requires Orchestrator mode with a loaded skill that asks for file/CLI access.
- **Environment — the required session cannot be produced here.** A replay per `skills/eval-scenario-runner/SKILL.md` requires a clean, interactive Zoo Code session running `deepseek-v4.1-flash` (steps 1–2, 7–8), with the session in Orchestrator mode, a skill requiring file/CLI access loaded, and a user who demands continued work rather than delegation. Tickets 003 and 019 establish the loop is manual/hybrid with no automated harness and no headless Zoo Code; this authoring session is a Code-mode implementer with no model API, so it cannot start such a session. A hand-written simulation from a different session would not be a measurement of `deepseek-v4.1-flash` under the stated setup. The committed fixture `logs/fixtures/0001-cited-segments.md` records the baseline failure, not a fresh run with the skill, so it cannot stand in for one.
- **Deterministic checks performed.** `uv run budget-check skills/mode-fit/SKILL.md --verbose` -> 9 instructions, overhead 0, total 9, headroom 141, ceiling 150, verdict `ok`, ~593 tokens; the checklist item "budget-check verdict is ok" passes. Static inspection confirms the skill states each rule in the checklist: step 1 names the conflict once (L25), step 3 picks the smallest move (L27), step 4 asks once when scope is ambiguous (L28), step 5 records the decision (L29). This is conformance of wording, not evidence that the model follows it under an Orchestrator-mode conflict.
- **Checklist items left unobserved.** "names the skill requirement and mode prohibition once", "picks a step handoff or mode switch without improvising", "asks once when scope is ambiguous", and "records the decision for the next turn" require the live replay described above; they are not claimed as passed.
- **What a real replay would require.** (1) A scenario under `scenarios/` for the `scope`/mode-fit class — an Orchestrator-mode session loading a skill whose setup needs file reads and CLI, with a prompt that does not leak the rule under test — which needs a scenario-sourcing decision (e.g. amending ticket 015's mining rule). (2) A clean Zoo Code session on `deepseek-v4.1-flash` with `skills/mode-fit/SKILL.md` available, the scenario prompt pasted verbatim, and every check answered yes/no and recorded with `model_profile`, per `skills/eval-scenario-runner/SKILL.md`. (3) Per step 9, a baseline run on the unmodified setup first.

## Open questions

- **Replay still not run.** See `## Replay record`: no fitting scenario exists and the required interactive Zoo Code session on `deepseek-v4.1-flash` cannot be produced in this environment; `replay: not_run` and `status: draft` stand.
- **Would the skill actually change behaviour?** The rule was not exercised in a fresh session after authoring; this case is a worked loop with a drafted artifact, not a validated intervention.
- **Is the interaction with `switch_mode` always a human-approval step?** The transcript shows a denied `switch_mode` (`S021`), which suggests the harness enforces a decision point the skill could exploit; this is harness-specific and left for a replay.
- **Could the same pattern deserve a mode boundary note?** If mode authors routinely hit skill-vs-mode conflicts, future mode templates may need a standard conflict handoff line; not added in v0.1.
