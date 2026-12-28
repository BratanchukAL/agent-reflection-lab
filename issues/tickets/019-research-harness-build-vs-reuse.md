---
id: 019
title: Research harness build vs reuse
status: closed
type: research
label: wayfinder:research
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: 2026-12-28
---

## Question

Should the lab eventually automate scenario replay by building on LangGraph/LangChain, by using what the current harness (Zoo Code) already exposes, or by adopting an existing evaluation product?

Produce a recommendation with these parts:

1. **What Zoo Code already provides** — subagent/task dispatch, mode switching, any scripting or batch surface, whether a mode can be invoked headlessly.
2. **What LangGraph/LangChain would add** — state machines, checkpointing, parallel fan-out, tracing. Specifically: does the lab's loop (chunk → reflect → dispatch) map onto a graph, or is it a straight pipeline that a shell script would do?
3. **Existing evaluation products** — promptfoo, Inspect, Braintrust, LangSmith evals, or equivalents. Note which support the lab's shape (markdown playbook in, per-rule compliance out) versus only LLM-as-judge scoring.
4. **Cost-complexity comparison** — lines of glue per option, and which option lets the playbook format from ticket 003 stay unchanged.
5. **Recommendation** — build, reuse, or stay manual, with the trigger condition that would change the answer.

Deliverable: the findings written into this ticket's resolution, plus a throwaway `research/harness-survey` branch if artifacts are needed. No production code, no build.

## Context

Ticket 003 settled that v0.1 runs playbooks manually and only the *format* must be adapter-ready. Ticket 012 ruled construction out of scope. This ticket exists so the build-vs-reuse decision is informed when the effort does come.

Relevant local evidence: this repository's own `.agents/skills/subagent-driven-development/` demonstrates a working subagent dispatch pattern, and `skills/` contains script helpers (`sdd-workspace`, `review-package`) that show what the current harness supports without external orchestration.

## Resolution

**Recommendation: build the automated harness on LangGraph/LangChain with local Ollama models when that effort starts. For v0.1 the loop stays manual and adapter-ready (tickets 003 and 012).**

The deciding factor is the testing environment: the lab needs a hermetic, finely controllable run around each scenario — fixed prompts, fixed tools, pinned local models, resettable state — and only a self-owned graph harness gives that. Ollama is installed on the dev machine with `bonsai-2:2b`, `bonsai-2:27b` and `gemma4:e4b`; these are the candidate local model profiles for the harness (record them in `MODEL-PROFILES.md` once actually run, per ticket 016).

### 1. What Zoo Code already provides

- **Subagent/task dispatch** — the `new_task` tool delegates to a child task in another mode; orchestrator workflows coordinate parallel children and parent/child recovery (see the `subagent-driven-development` skill and its `scripts/` helpers).
- **Mode switching** — modes and per-mode tool restrictions exist; switching is UI-driven.
- **Script/batch surface** — bash helpers only (`sdd-workspace`, `review-package`, `task-brief`, `sdd-repo`); no batch runner for scenarios exists.
- **Headless mode** — removed: Zoo Code v3.104.0 dropped the command-line interface, the custom tools experiment and automatic settings import (changelog). The IPC/bridge is internal to the extension host. Zoo Code therefore cannot drive scenarios headlessly; every run is an interactive VS Code session.
- **Consequence:** the harness cannot batch or compare runs inside the current harness. Automation must live outside Zoo Code.

### 2. What LangGraph/LangChain would add

- **State graph** — nodes/edges over a typed state; branching, loops and fan-out are native.
- **Checkpointing / durable execution** — SQLite/Postgres checkpointers; resume a failed run from its last saved state.
- **Parallel fan-out** — independent scenario/model runs in parallel.
- **Human-in-the-loop interrupts** — pause for approval, inspect or modify state.
- **Tracing** — LangSmith integration; local runs can log via callbacks without the hosted service.
- **Ollama integration** — `langchain-ollama` chat/embedding models for the bonsai/gemma families.
- **Shape fit** — the lab's loop (chunk → reflect → dispatch) is a mostly straight pipeline; a shell script would handle a single pass. A graph is justified only by the harness's needs: branching on check failures, retries, a parallel scenario × model matrix, isolated per-scenario state and resumable runs. Those are exactly the requirements of a controlled test environment.

### 3. Existing evaluation products

- **promptfoo** — YAML config, deterministic assertions in Python/JavaScript (`type: python`, `type: javascript`, `is-json`), `ollama:chat:<model>` provider, custom Python provider (`file://./provider.py`), trajectory assertions over traces. Closest to "markdown playbook in, per-rule compliance out" with near-zero glue, but its unit is a prompt/model call, not an agent-with-tools loop and not the lab's multi-stage reflection pipeline.
- **Inspect AI** — Python tasks/solvers/scorers/agents (`react()`, `basic_agent`), sandboxed tool use, Ollama provider, run logs, deterministic scorers. Strongest for agentic tool-loop evaluation and sandbox isolation; heavier than promptfoo, closer to a framework build than to config.
- **Braintrust / LangSmith evals** — hosted platforms, score/LLM-as-judge oriented, remote data plane; poor fit for a local hermetic loop.

### 4. Cost-complexity comparison

Rough order-of-magnitude estimates:

| Option | Glue | Playbook from ticket 003 unchanged? | Controlled environment |
|---|---|---|---|
| Manual (Zoo Code) | 0 | yes | no — interactive, no batch |
| promptfoo | ~1 YAML + assertions | yes — checks map to `assert` | partial — prompt-level, model provider only |
| Inspect AI | ~100–200 lines Python task/scorer | yes | yes — sandbox + tools |
| LangGraph/LangChain | ~300–500 lines graph + runner | yes — adapter reads the same front-matter | yes — full ownership |

Playbook format stays unchanged in every option: stable `id`, explicit model-profile tag, machine-checkable yes/no checks (tickets 003 and 029).

### 5. Recommendation and trigger to change

- **Build on LangGraph/LangChain + Ollama** as the harness for the later effort. Rationale: the lab needs a hermetic, finely controllable environment — pinned local models, isolated state, resumable runs, a parallel scenario × model matrix — which Zoo Code no longer exposes headlessly and which promptfoo/Inspect only partially provide.
- **Stay manual for v0.1** — per tickets 003 and 012 the build is out of scope for this map.
- **Trigger to change this answer:** if the first automated need is only deterministic per-rule yes/no scoring of a prompt against a model (no tool loop, no graph state), adopt promptfoo directly; if a sandboxed tool-loop agent evaluation is needed before a full harness, Inspect AI is cheaper than a LangGraph build.

No throwaway `research/harness-survey` branch was created: the findings live in this resolution and no code artifacts are needed. No production code was written.
