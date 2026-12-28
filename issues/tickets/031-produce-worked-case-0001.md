---
id: 031
title: Produce worked case 0001
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [020, 025, 021]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
---

## Question

Produce `logs/0001-*`: the single end-to-end demonstration that the loop works. This is the artifact that makes the README's thesis provable, and per ticket 018 the map cannot close without it.

## Source material

`logs/roo_task_dec-13-2026_2-44-15-pm.md` — 23,228 lines, a Roo task transcript from the `ai-legal-assistant` project, executing a plan under `subagent-driven-development`.

## Procedure

1. Run `tools/log-extract --index` on the transcript. Read the index, not the transcript.
2. Use `--slice` on the segments that the index flags as struggle signals.
3. Apply `skills/session-retro` with the model-profile and instruction-budget dimensions.
4. Classify the failure (one `failure_class` from the schema).
5. Apply the dispatch rule and record the verdict, even if the verdict is `none`.
6. Produce the artifact the verdict calls for — or, if `none`, record why.
7. Fill the acceptance checklist and the replay result.

## What the case must be honest about

The transcript comes from another project with a different stack, its own `AGENTS.md`, its own `GLOSSARY.md`, and a large `plans/` tree. Findings that depend on that project's specifics are not portable and must be labelled as such. A case that invents a lab-relevant lesson from unrelated material would poison the repo's credibility worse than having no case at all.

If the honest verdict is that this transcript teaches the lab nothing beyond "the extractor works", record `output: none` and say so, then produce a second short case from a small, controlled session in this repository instead — the map requires a demonstrated loop, not a dramatic finding.

## Deliverables

- `logs/0001-<slug>.md` conforming to `templates/reflection.md`.
- The artifact it dispatched to, if any.
- A short pointer in the case to the exact index segment ids that carried the evidence, so a reader can verify without re-reading 23k lines.

## Acceptance

- The case file has every required front-matter key populated.
- Every claim about the transcript is traceable to a segment id.
- The dispatch verdict follows the ordered rule and is justified in one paragraph.
- The acceptance checklist is filled, not copied from the template.
- A reader can follow the case from index to verdict without opening the raw transcript.

## Resolution

Worked case 0001 produced end-to-end from the only archived transcript in `logs/`, `logs/roo_task_dec-13-2026_2-44-15-pm.md` (`ai-legal-assistant`, Zoo Code, `deepseek-v4.1-flash`).

**Case:** [`logs/0001-mode-conflict-handoff.md`](../../logs/0001-mode-conflict-handoff.md) — front-matter has every ticket 007 key: `id: 0001`, `title: Mode conflict loop instead of handoff`, `date: 2026-12-28`, `source_project: ai-legal-assistant`, `harness: zoo-code`, `model_profile: deepseek-v4.1-flash`, `task` one line, `failure_class: scope`, `hypothesis`, `output: skill`, `artifact: skills/mode-fit/SKILL.md`, a filled five-item `checklist`, `replay: not_run`, `status: draft`.

**Extraction.** `uv run log-extract logs/roo_task_dec-13-2026_2-44-15-pm.md --index` (272 lines) read first; then `--slice` on the segments that carried the finding: `S001`, `S002`, `S003`, `S004`, `S006`, `S008`, `S009`, `S013`, `S014`, `S016`, `S018`, `S019`, `S020`, `S021`, `S023`, `S024`, `S026` (plus `S310`, `S315`, `S325` checked and set aside as unrelated stale-listing noise). The raw transcript was never read whole.

**Classification.** `failure_class: scope`. The loaded skill (`subagent-driven-development`, `S003`–`S004`) required file reads, CLI and worktree setup; the Orchestrator mode forbids exactly those (`S008`). The agent recognised the conflict then tried two whole-task extremes — delegating the entire plan (`S014`, interrupted and returned as the transcript's only tool error in `S016`) and switching mode for the whole task (`S019`, denied in `S021` with "Delegate Setup to CODE") — before choosing the smallest move, a Setup-only `new_task` (`S024`), which succeeded (`S026`). The mechanical index is otherwise clean: no repeated edits/reads/failed commands; the single error is the user interruption, so this is judgement scope, not tool economy or instruction overload.

**Dispatch (ticket 017 order, first match).** Tool rejected — a handoff-scope decision cannot be expressed mechanically. Skill accepted — a repeatable behavioural rule for skill-vs-mode capability conflict, with no role/permission component; no existing skill (session-retro, context-budget, agent-md-authoring, skill-portability, eval-scenario-runner) covers it. Mode rejected after skill matched — a composite stance would cost the most and duplicate existing modes' prohibitions/handoff. None rejected — observable and recurring in the model profile record.

**Artifact produced:** [`skills/mode-fit/SKILL.md`](../../skills/mode-fit/SKILL.md) — `name: mode-fit`, `models: [deepseek-v4.1-flash]`, `origin: none`; steps: name the conflict once, stop reasoning around it, choose the smallest move (step handoff vs mode switch), ask once when ambiguous, record the decision; boundaries and references included.

**Budget-check evidence** (`uv run budget-check skills/mode-fit/SKILL.md --verbose`): ceiling 150, harness baseline 0 — 9 instructions, total 9, headroom 141, verdict `ok`, tokens ~593, exit 0. With `--baseline 50` — 9 instructions, overhead 50, total 59, headroom 91, verdict `ok`, exit 0. The `ai-legal-assistant` steering files were not present as repo files, so no budget number is claimed for them.

**Replay:** `replay: not_run` — the case is `scope`, so no mined scenario under ticket 015's rule, and no Zoo Code Orchestrator-mode replay was available in this lab session. Recorded honestly in the case's Open questions.

**Portability honesty.** Project-specific findings (plan layout, uv commands, worktree naming, Russian chat phrasing) are labelled non-portable in the case; the lesson kept is only the portable conflict pattern. Because a real, verifiable loop was carried from index to shipped skill, the ticket's "second short case from this repo" fallback was not needed.
