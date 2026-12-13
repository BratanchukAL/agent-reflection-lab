---
id: 019
title: Research harness build vs reuse
status: open
type: research
label: wayfinder:research
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: null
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
