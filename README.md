# agent-reflection-lab

## What this is

A lab that turns AI-agent session logs and edge cases into reusable skills, modes, and tools. Instead of letting findings die in chat history, a transcript is indexed, sliced, reflected on, classified, and dispatched into a durable artifact — a skill, a mode, a deterministic tool, or an explicit `none`. Every artifact is written in English, versioned in this repository, and tagged against the model profiles it was actually exercised on.

## Goals

1. **Close the loop from experience to skill** — stop losing findings in chat history; systematically convert them into reusable modules.
2. **Reduce repeat failures** — find recurring agent failures, hallucinations, and bottlenecks, and close them with explicit rules and constraints.
3. **Build a library of modes** — verified role and behaviour configurations for distinct stages of work (research, architecture, review, debugging).
4. **Standardise skill and reflection structure** — one format for case write-ups and skill authoring, adaptable to different agents and frameworks.
5. **Be an open knowledge base** — share real cases of prompt and tool evolution so others reuse the patterns or propose better ones.

## Roadmap

Short, ordered, and honest about what is done. v0.1 artifacts are shipped; open follow-ups are tracked as tickets.

| Step | State | Evidence |
|---|---|---|
| Reflection case schema | Done | [`templates/reflection.md`](templates/reflection.md) ([ticket 007](issues/tickets/007-reflection-case-schema.md), [ticket 022](issues/tickets/022-author-templates.md)) |
| Deterministic tools (`log-extract`, `budget-check`, `issues-index`) | Done | [`tools/README.md`](tools/README.md), [`utils/src/agent_reflection_lab/`](utils/src/agent_reflection_lab/) ([ticket 020](issues/tickets/020-build-log-extract.md), [ticket 021](issues/tickets/021-build-budget-check.md), [ticket 033](issues/tickets/033-generate-issues-index.md)) |
| Model-profile record seeded | Done | [`MODEL-PROFILES.md`](MODEL-PROFILES.md) ([ticket 024](issues/tickets/024-seed-model-profiles.md)) |
| Starter skill set | Done | 6 skills under [`skills/`](skills/): [`session-retro`](skills/session-retro/SKILL.md), [`context-budget`](skills/context-budget/SKILL.md), [`agent-md-authoring`](skills/agent-md-authoring/SKILL.md), [`skill-portability`](skills/skill-portability/SKILL.md), [`eval-scenario-runner`](skills/eval-scenario-runner/SKILL.md), and [`mode-fit`](skills/mode-fit/SKILL.md) (tickets [009](issues/tickets/009-v0-1-inventory.md), [025](issues/tickets/025-author-session-retro.md)–[029](issues/tickets/029-author-eval-scenario-runner.md), [031](issues/tickets/031-produce-worked-case-0001.md)) |
| Starter mode set | Done | 4 modes under [`modes/`](modes/): [`research`](modes/research/MODE.md), [`architect`](modes/architect/MODE.md), [`reviewer`](modes/reviewer/MODE.md), [`debugger`](modes/debugger/MODE.md) ([ticket 030](issues/tickets/030-author-modes.md)) |
| Model-portability tagging in skill front-matter | Done | Authored in [`skills/skill-portability/SKILL.md`](skills/skill-portability/SKILL.md) ([ticket 004](issues/tickets/004-model-profiles-artifact.md), [ticket 028](issues/tickets/028-author-skill-portability.md)) |
| Evaluation corpus (seed scenarios) | Done | 5 scenarios under [`scenarios/`](scenarios/): [`create-endpoint`](scenarios/create-endpoint.md), [`fix-bug`](scenarios/fix-bug.md), [`refactor-module`](scenarios/refactor-module.md), [`thread-config`](scenarios/thread-config.md), [`write-test`](scenarios/write-test.md) ([ticket 029](issues/tickets/029-author-eval-scenario-runner.md)) |
| Glossary and repo agent conventions | Done | [`GLOSSARY.md`](GLOSSARY.md) ([ticket 034](issues/tickets/034-write-glossary.md)), [`AGENTS.md`](AGENTS.md) ([ticket 035](issues/tickets/035-add-agents-md.md)) |
| Worked case 0001 (end-to-end proof) | Done | [`logs/0001-mode-conflict-handoff.md`](logs/0001-mode-conflict-handoff.md) ([ticket 031](issues/tickets/031-produce-worked-case-0001.md)); cited segments reproducible from [`logs/fixtures/0001-cited-segments.md`](logs/fixtures/0001-cited-segments.md) ([ticket 037](issues/tickets/037-case-0001-reproducibility.md)); replay not yet run ([ticket 038](issues/tickets/038-run-case-0001-replay.md)) |
| Later harness decision (LangGraph/LangChain build) | Decided, deferred | Surveyed in [ticket 019](issues/tickets/019-research-harness-build-vs-reuse.md); v0.1 stays manual and adapter-ready ([ticket 003](issues/tickets/003-hybrid-harness-adapter-ready.md)) |

## How the loop works

1. **Capture a transcript** — save the raw session log under [`logs/`](logs/). Russian is permitted in raw inputs; everything committed is English.
2. **Extract an index** — `uv run log-extract <transcript> --index` prints the outline; `uv run log-extract <transcript> --slice S012` pulls one segment. The whole transcript is never read at once.
3. **Reflect and classify** — fill [`templates/reflection.md`](templates/reflection.md) into `logs/NNNN-slug.md`: observations, evidence with segment ids, failure class, hypothesis, decision rationale. See the worked example [`logs/0001-mode-conflict-handoff.md`](logs/0001-mode-conflict-handoff.md).
4. **Dispatch** — test the correction in this order, stop at the first match: **tool** (deterministic and mechanical), **skill** (repeatable behavioural rule), **mode** (composite stance: role + skills + rules + permissions), **none** (log and close). Record the verdict as `output:` in the case. Author the artifact from [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md) or [`templates/mode-template/MODE.md`](templates/mode-template/MODE.md), and check its instruction budget with `uv run budget-check <file>`.
5. **Measure with the scenario corpus** — replay the scenario playbooks built from [`templates/scenario.md`](templates/scenario.md) (seed corpus under [`scenarios/`](scenarios/)) against the change, recording per-check pass/fail with the model profile named.

## Directory map

- [`.agents/skills/`](.agents/skills/) — upstream vendor copy of the superpowers skill set. **Read-only for this lab; never edited.** ([ticket 011](issues/tickets/011-skills-directory-boundary.md))
- [`skills/`](skills/) — the lab's own output skills: every skill authored by a reflection case lands here (6 skills shipped).
- [`modes/`](modes/) — lab-owned mode definitions: `research`, `architect`, `reviewer`, `debugger` (4 modes shipped).
- [`scenarios/`](scenarios/) — seed evaluation scenarios, one playbook per file (5 scenarios shipped).
- [`templates/`](templates/) — lab-owned scaffolding: [`reflection.md`](templates/reflection.md), [`skill-template/SKILL.md`](templates/skill-template/SKILL.md), [`mode-template/MODE.md`](templates/mode-template/MODE.md), [`scenario.md`](templates/scenario.md).
- [`tools/`](tools/) — agent-facing schemas for the deterministic tools ([`log-extract.json`](tools/log-extract.json), [`budget-check.json`](tools/budget-check.json), [`issues-index.json`](tools/issues-index.json)); implementations in [`utils/src/agent_reflection_lab/`](utils/src/agent_reflection_lab/), run through `uv`.
- [`logs/`](logs/) — raw transcripts and source articles, plus reflection cases (`logs/NNNN-slug.md`). The raw inputs are Russian-language; cases are English.
- [`issues/`](issues/) — the local Markdown decision tracker; [`issues/README.md`](issues/README.md) is generated, never hand-edited.

## Where things live

- [`MODEL-PROFILES.md`](MODEL-PROFILES.md) — authoritative record of how models behave in this lab; `unknown` is a valid value, never a guess.
- [`GLOSSARY.md`](GLOSSARY.md) — shared vocabulary; one term, one meaning.
- [`issues/wayfinder-map.md`](issues/wayfinder-map.md) — the current effort: destination, decisions so far, open tickets.
- [`templates/reflection.md`](templates/reflection.md) — the case schema every reflection case follows.
- [`AGENTS.md`](AGENTS.md) — conventions for agents working in this repository.
