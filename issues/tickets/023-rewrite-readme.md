---
id: 023
title: Rewrite README with Goals Roadmap and loop
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: [022, 024]
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
---

## Question

The current `README.md` is ten lines: a title, one sentence, and a bare directory list. It carries no Goals, no Roadmap, no explanation of the loop, and describes directories that were empty. Rewrite it as the repository's public face.

## Required sections

1. **What this is** — one paragraph: a lab that turns session logs and edge cases into reusable skills, modes, and tools.
2. **Goals** — five goals, translated from the user's draft and tightened:
   - Close the loop from experience to skill: stop losing findings in chat history, systematically convert them into reusable modules.
   - Reduce repeat failures: find recurring agent failures, hallucinations, and bottlenecks, and close them with explicit rules and constraints.
   - Build a library of modes: verified role and behaviour configurations for distinct stages of work (research, architecture, review, debugging).
   - Standardise skill and reflection structure: one format for case write-ups and skill authoring, adaptable to different agents and frameworks.
   - Be an open knowledge base: share real cases of prompt and tool evolution so others reuse the patterns or propose better ones.
3. **Roadmap** — short, honest, and ordered: the reflection protocol and case schema, the starter skill set, model-portability tagging, the evaluation corpus, and the later harness decision. Mark what is done and what is not.
4. **How the loop works** — the five steps a reader can follow: capture a transcript, extract an index, reflect and classify, dispatch to tool/skill/mode/none, measure with the scenario corpus. Point at the template files.
5. **Directory map** — state the boundary from ticket 011 explicitly: `.agents/skills/` is the upstream vendor copy and is never edited; `skills/` is the lab's output; `modes/`, `templates/`, `tools/`, `logs/`, `issues/` are lab-owned.
6. **Where things live** — links to `MODEL-PROFILES.md`, `issues/wayfinder-map.md` for the current effort, and `templates/reflection.md`.

## Constraints

- Aim for under ~120 lines. The README is read by humans; keep it dense and link out rather than inlining.
- Do not describe anything that does not exist yet in the repository. If a section must reference an unwritten artifact, say plainly that it is planned and link the ticket.
- No badges, no marketing tone, no effort estimates.

## Acceptance

- A reader who has never seen the repo can state what it does, what the five goals are, and the five loop steps, from the README alone.
- Every linked path resolves.
- The Goals section covers all five goals above.

## Resolution

Rewrote [`README.md`](README.md) as the repository's public face, 54 lines, with the six required sections:

1. **What this is** — one paragraph: the lab turns session logs and edge cases into reusable skills, modes, and tools.
2. **Goals** — all five goals from the ticket, translated and tightened.
3. **Roadmap** — an ordered table marking done vs planned: reflection case schema (`templates/reflection.md`), deterministic tools (`tools/README.md`, `utils/src/agent_reflection_lab/`), and seeded `MODEL-PROFILES.md` done; starter skill set (tickets 025–029), starter mode set (ticket 030), model-portability tagging (ticket 028), and seed scenario corpus (ticket 029) marked planned; LangGraph harness decision surveyed in ticket 019 and deferred, v0.1 stays manual and adapter-ready; worked case 0001 planned (ticket 031).
4. **How the loop works** — the five steps (capture transcript → `uv run log-extract --index` / `--slice` → fill `templates/reflection.md` → dispatch tool/skill/mode/none with `uv run budget-check` → measure with scenario playbooks from `templates/scenario.md`).
5. **Directory map** — the ticket 011 boundary stated explicitly: `.agents/skills/` is upstream vendor copy, never edited; `skills/` is the lab's output; `modes/`, `templates/`, `tools/`, `logs/`, `issues/` are lab-owned. Directories that do not exist yet (`skills/`, `modes/`, `scenarios/`) are marked as such in prose, not linked.
6. **Where things live** — links to `MODEL-PROFILES.md`, `issues/wayfinder-map.md`, `templates/reflection.md`, `AGENTS.md`.

Verification: 44 Markdown links, all resolve to existing paths; 54 lines (under the ~120 budget). No badges, marketing tone, or effort estimates.
