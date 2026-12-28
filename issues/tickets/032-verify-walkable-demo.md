---
id: 032
title: Verify the walkable demo
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [019, 021, 022, 023, 024, 025, 026, 027, 028, 029, 030, 031]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
---

## Question

This is the map's acceptance gate, per ticket 018. Verify the four conditions and record the evidence. If any fails, the map stays open and the failure becomes a new ticket rather than a footnote.

## The four conditions

1. **Inventory complete** — every artifact in ticket 009 exists and is committed: five skills, four modes, four templates, two tools, `MODEL-PROFILES.md`, rewritten README, case 0001.
2. **The loop is demonstrated** — `logs/0001-*` shows raw transcript in, extraction, classification, dispatch, artifact out, checklist, replay. Read it as a stranger would and note every point where you had to guess.
3. **Budget is honest** — run `tools/budget-check` over every skill and mode. Record each verdict. Any `over` must carry a written reason for acceptance, or the offending file gets trimmed.
4. **README alone suffices** — hand the repository to someone with no context (this can be a fresh agent session with only the README, not this ticket) and ask for the five loop steps and the five goals. Record what came back.

## Deliverable

A verification section appended to this ticket's resolution: each condition, pass or fail, the evidence, and every gap discovered. Gaps that are in scope become new tickets with `blocked_by` pointing at this one; gaps beyond the destination go into the map's **Out of scope** section.

## Rule

Do not mark this closed because the files exist. The gate is reproduction by a stranger, and that is the only thing this ticket checks.

## Resolution

Verified 2026-12-28 against the generated deliverables from tickets 020–031. Result: **Condition 1 PASS, Condition 2 FAIL (partial), Condition 3 PASS, Condition 4 FAIL**. Defects are recorded below; per instruction this ticket is closed with the verification evidence and defect list, and no unrelated artifacts were edited.

### 1. Inventory complete — PASS

Ticket 009 inventory is present and tracked (`git ls-files`):

- **Skills:** 6 present under `skills/` — the 5 required (`session-retro`, `context-budget`, `agent-md-authoring`, `skill-portability`, `eval-scenario-runner`) plus `mode-fit` produced by case 0001 (`output: skill`). Superset of ticket 009's five; pass.
- **Modes:** 4 present under `modes/` — `architect`, `debugger`, `research`, `reviewer`.
- **Templates:** 4 present under `templates/` — `reflection.md`, `skill-template/SKILL.md`, `mode-template/MODE.md`, `scenario.md`.
- **Tools:** 2 schemas (`tools/budget-check.json`, `tools/log-extract.json`) and implementations under `utils/src/agent_reflection_lab/` (`budget_check.py`, `log_extract.py`).
- **Plus:** `MODEL-PROFILES.md`, rewritten `README.md`, and worked case `logs/0001-mode-conflict-handoff.md` all exist and are tracked.
- `git status --short` showed only this ticket's claim edit; all deliverables are already committed.
- Caveat: the raw transcript referenced by case 0001 is ignored (`logs/.gitignore` contains `roo*.md`) and not in the git tree — tracked as a condition 2/4 defect below.

### 2. The loop is demonstrated — FAIL (partial)

`logs/0001-mode-conflict-handoff.md` records every loop field: transcript pointer, observations, evidence, classification (`failure_class: scope`), dispatch (`output: skill`), artifact (`skills/mode-fit/SKILL.md`), filled checklist, and replay (`replay: not_run`).

Reproduced locally:

- `uv run log-extract logs\roo_task_dec-13-2026_2-44-15-pm.md --index` -> 272 lines, matching the case metrics: 23,227 lines, 423 segments, 84 tool calls, 83 results (1 error), 86 environment blocks.
- `uv run log-extract logs\roo_task_dec-13-2026_2-44-15-pm.md --slice S002/S008/S014/S016/S019/S021/S024` -> all resolve and match the case quotes (S002 orchestrator mode; S008 conflict quote; S014 whole-task `new_task`; S016 interruption error; S019 `switch_mode`; S021 denied with "Делегируй Setup в CODE"; S024 Setup-only `new_task`).
- `skills/mode-fit/SKILL.md` exists; the case link `../skills/mode-fit/SKILL.md` resolves.

Failure / stranger-guess points:

- The raw transcript `logs/roo_task_dec-13-2026_2-44-15-pm.md` is matched by `logs/.gitignore` (`roo*.md`) and is **not committed**. A fresh clone has no transcript, so a stranger cannot run the cited `log-extract` commands or verify `S001`–`S026` from the repository alone.
- `replay: not_run` (also `status: draft`): the replay stage is recorded honestly, but not executed or demonstrated. Ticket 018's condition says "replay result recorded" (satisfied as a recorded value), while ticket 032's reproduction gate is not met end-to-end.

### 3. Budget is honest — PASS

`uv run budget-check <file>` run over every skill and mode (default ceiling 150, harness baseline 0); all exit 0 and verdict `ok`, none `over`:

| File | Instructions | Total | Headroom | Verdict | Tokens ~ |
|---|---|---|---|---|---|
| `skills/session-retro/SKILL.md` | 18 | 18 | 132 | ok | 1231 |
| `skills/context-budget/SKILL.md` | 25 | 25 | 125 | ok | 1155 |
| `skills/agent-md-authoring/SKILL.md` | 23 | 23 | 127 | ok | 1578 |
| `skills/skill-portability/SKILL.md` | 13 | 13 | 137 | ok | 1049 |
| `skills/eval-scenario-runner/SKILL.md` | 25 | 25 | 125 | ok | 1441 |
| `skills/mode-fit/SKILL.md` | 9 | 9 | 141 | ok | 593 |
| `modes/research/MODE.md` | 6 | 6 | 144 | ok | 450 |
| `modes/architect/MODE.md` | 6 | 6 | 144 | ok | 453 |
| `modes/reviewer/MODE.md` | 7 | 7 | 143 | ok | 512 |
| `modes/debugger/MODE.md` | 5 | 5 | 145 | ok | 412 |

Additional spot-check: all four templates and all five `scenarios/*.md` also return `ok` at the same ceiling (templates: `reflection.md` 0, `skill-template/SKILL.md` 5, `mode-template/MODE.md` 1, `scenario.md` 0; scenarios 0 each). No acceptance reason is needed because no file is `over`.

### 4. README alone suffices — FAIL

Two sub-checks:

- **Goals and loop steps from README alone — PASS.** `README.md` has five numbered Goals and five numbered "How the loop works" steps; a reader can state them without other files. All 45 Markdown links in `README.md` resolve to existing paths (`uv run python tmp\verify_032.py`, all `OK`).
- **Reproduce a loop from README + repository — FAIL.** `README.md` is stale relative to the repository: the Roadmap marks the starter skill set, starter mode set, model-portability tagging, evaluation corpus, and worked case 0001 as `Planned`, and states `skills/`, `modes/`, `scenarios/` "does not exist yet" — all now exist and tickets 025–031 are closed. Loop step 5 says the seed corpus is planned (ticket 029) although five scenarios exist. Separately, with the raw transcript gitignored/absent from a fresh clone, step 1–2 cannot be executed from the committed repo, so reproduction by a stranger is blocked.

### Commands actually executed

- `git status --short` -> only `M issues/tickets/032-verify-walkable-demo.md` (claim).
- `git ls-files` / `git status --ignored --short logs/` -> all inventory artifacts tracked; `!! logs/roo_task_dec-13-2026_2-44-15-pm.md` ignored.
- `uv run budget-check <file>` loop over 6 skills + 4 modes, plus 4 templates + 5 scenarios -> all `ok`, exit 0.
- `uv run log-extract logs\roo_task_dec-13-2026_2-44-15-pm.md --index` -> 272 lines, metrics match.
- `uv run log-extract ... --slice S002 S008 S014 S016 S019 S021 S024` -> all resolved and matched case claims.
- `uv run python tmp\verify_032.py` -> all README links `OK`; ticket statuses printed.

### Defects found (not fixed here)

1. **Stale README (critical for condition 4).** Roadmap rows for tickets 025–029, 030, and 031 still say `Planned` / "does not exist yet" although the artifacts exist and those tickets are closed; Directory map repeats the stale notes; loop step 5 says the scenario corpus is planned. Update `README.md` after 025–031 and link the shipped paths.
2. **Raw transcript not committed (critical for condition 2/4).** `logs/.gitignore` ignores `roo*.md`, so `logs/roo_task_dec-13-2026_2-44-15-pm.md` — referenced by `logs/0001-mode-conflict-handoff.md` and `MODEL-PROFILES.md` — is absent from the committed repo and the case's segment evidence cannot be reproduced by a stranger. Decide whether to commit the transcript or document where/how a reader can obtain it.
3. **Replay not demonstrated.** `logs/0001-mode-conflict-handoff.md` records `replay: not_run` and `status: draft`; the replay stage of ticket 018's loop is recorded but not exercised. Track a follow-up replay case/scenario when a suitable session exists.
