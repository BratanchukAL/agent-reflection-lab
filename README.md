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

Short, ordered, and honest about what is done.

| Step | State | Evidence |
|---|---|---|
| Reflection case schema | Done | [`templates/reflection.md`](templates/reflection.md) ([ticket 007](issues/tickets/007-reflection-case-schema.md), [ticket 022](issues/tickets/022-author-templates.md)) |
| Deterministic tools (`log-extract`, `budget-check`) | Done | [`tools/README.md`](tools/README.md), [`utils/src/agent_reflection_lab/`](utils/src/agent_reflection_lab/) |
| Model-profile record seeded | Done | [`MODEL-PROFILES.md`](MODEL-PROFILES.md) ([ticket 024](issues/tickets/024-seed-model-profiles.md)) |
| Starter skill set (`session-retro`, `context-budget`, `agent-md-authoring`, `skill-portability`, `eval-scenario-runner`) | Planned | `skills/` does not exist yet; inventory in [ticket 009](issues/tickets/009-v0-1-inventory.md), authoring in tickets [025](issues/tickets/025-author-session-retro.md), [026](issues/tickets/026-author-context-budget.md), [027](issues/tickets/027-author-agent-md-authoring.md), [028](issues/tickets/028-author-skill-portability.md), [029](issues/tickets/029-author-eval-scenario-runner.md) |
| Starter mode set (`research`, `architect`, `reviewer`, `debugger`) | Planned | `modes/` does not exist yet; ticket [030](issues/tickets/030-author-modes.md) |
| Model-portability tagging in skill front-matter | Planned | Form decided in [ticket 004](issues/tickets/004-model-profiles-artifact.md); authored by [ticket 028](issues/tickets/028-author-skill-portability.md) |
| Evaluation corpus (seed scenarios) | Planned | `scenarios/` does not exist yet; ticket [029](issues/tickets/029-author-eval-scenario-runner.md) |
| Later harness decision (LangGraph/LangChain build) | Decided, deferred | Surveyed in [ticket 019](issues/tickets/019-research-harness-build-vs-reuse.md); v0.1 stays manual and adapter-ready ([ticket 003](issues/tickets/003-hybrid-harness-adapter-ready.md)) |
| Worked case 0001 (end-to-end proof) | Planned | Ticket [031](issues/tickets/031-produce-worked-case-0001.md) |

## How the loop works

1. **Capture a transcript** — save the raw session log under [`logs/`](logs/). Russian is permitted in raw inputs; everything committed is English.
2. **Extract an index** — `uv run log-extract <transcript> --index` prints the outline; `uv run log-extract <transcript> --slice S012` pulls one segment. The whole transcript is never read at once.
3. **Reflect and classify** — fill [`templates/reflection.md`](templates/reflection.md) into `logs/NNNN-slug.md`: observations, evidence with segment ids, failure class, hypothesis, decision rationale.
4. **Dispatch** — test the correction in this order, stop at the first match: **tool** (deterministic and mechanical), **skill** (repeatable behavioural rule), **mode** (composite stance: role + skills + rules + permissions), **none** (log and close). Record the verdict as `output:` in the case. Author the artifact from [`templates/skill-template/SKILL.md`](templates/skill-template/SKILL.md) or [`templates/mode-template/MODE.md`](templates/mode-template/MODE.md), and check its instruction budget with `uv run budget-check <file>`.
5. **Measure with the scenario corpus** — replay the scenario playbooks built from [`templates/scenario.md`](templates/scenario.md) against the change, recording per-check pass/fail with the model profile named. The seed corpus is planned (ticket [029](issues/tickets/029-author-eval-scenario-runner.md)).

## Directory map

- [`.agents/skills/`](.agents/skills/) — upstream vendor copy of the superpowers skill set. **Read-only for this lab; never edited.** ([ticket 011](issues/tickets/011-skills-directory-boundary.md))
- `skills/` — the lab's own output skills. Every skill authored by a reflection case lands here. *(Not created yet; planned in tickets 025–029.)*
- `modes/` — lab-owned mode definitions. *(Not created yet; planned in ticket 030.)*
- [`templates/`](templates/) — lab-owned scaffolding: [`reflection.md`](templates/reflection.md), [`skill-template/SKILL.md`](templates/skill-template/SKILL.md), [`mode-template/MODE.md`](templates/mode-template/MODE.md), [`scenario.md`](templates/scenario.md).
- [`tools/`](tools/) — agent-facing schemas for the deterministic tools ([`log-extract.json`](tools/log-extract.json), [`budget-check.json`](tools/budget-check.json)); implementations in [`utils/src/agent_reflection_lab/`](utils/src/agent_reflection_lab/), run through `uv`.
- [`logs/`](logs/) — raw transcripts and source articles, plus reflection cases (`logs/NNNN-slug.md`). The raw inputs are Russian-language; cases are English.
- [`issues/`](issues/) — the local Markdown decision tracker; [`issues/README.md`](issues/README.md) is generated, never hand-edited.

## Where things live

- [`MODEL-PROFILES.md`](MODEL-PROFILES.md) — authoritative record of how models behave in this lab; `unknown` is a valid value, never a guess.
- [`issues/wayfinder-map.md`](issues/wayfinder-map.md) — the current effort: destination, decisions so far, open tickets.
- [`templates/reflection.md`](templates/reflection.md) — the case schema every reflection case follows.
- [`AGENTS.md`](AGENTS.md) — conventions for agents working in this repository.
