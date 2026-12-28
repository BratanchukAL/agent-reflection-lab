<!-- generated: regenerate after any ticket status change -->

# Tracker index

Map: [Agent Reflection Lab — way to v0.1](wayfinder-map.md). Destination: a published, walkable v0.1 system in `agent-reflection-lab`: README with Goals + Roadmap, a reflection protocol that turns a raw session transcript into a shipped artifact (skill, mode, or tool), the starter skill/mode/template inventory, a `budget-check` and `log-extract` tool, and one real end-to-end worked case proving the loop works.

Generated file. Do not edit by hand; regenerate from ticket front-matter with `uv run issues-index`.

## Frontier — open, unblocked

| id | ticket | type | claimed | question |
|---|---|---|---|---|
| 036 | [Refresh README after v0.1 artifacts](tickets/036-refresh-readme-after-v0-1.md) | task | unclaimed | README's Roadmap and Directory map still mark `skills/`, `modes/`, `scenarios/`, worked case 0001, and tickets 025–031 as Planned / "does not exist yet", but those artifacts now exist and those tickets are closed. |
| 037 | [Make worked case 0001 reproducible for a fresh reader](tickets/037-case-0001-reproducibility.md) | task | unclaimed | `logs/0001-mode-conflict-handoff.md` cites segments from `logs/roo_task_dec-13-2026_2-44-15-pm.md`, but `logs/.gitignore` ignores `roo*.md`, so the transcript is absent from a fresh clone. |
| 038 | [Exercise case 0001 replay](tickets/038-run-case-0001-replay.md) | task | unclaimed | Case 0001 records `replay: not_run` and `status: draft`; the lab's loop includes measuring the dispatched artifact via a scenario/replay (`skills/eval-scenario-runner/SKILL.md`). |

## Blocked — open, waiting

| id | ticket | waits on |
|---|---|---|
| — | _none_ | — |

## Closed — decisions so far

- [Destination is a walkable v0.1 system](tickets/001-destination-walkable-v0-1.md): A published, walkable v0.1 system. The repository's premise is that chaotic prompt experiments become reproducible; that claim is only credible when a reader…
- [Portability means model portability](tickets/002-portability-means-model-portability.md): Model portability. The user clarified that the original phrasing meant the model itself: parameter class, context size, vendor. Harness portability was named…
- [Hybrid harness, adapter-ready](tickets/003-hybrid-harness-adapter-ready.md): Hybrid, adapter-ready. Scenario playbooks are Markdown and are run manually in the current harness (Zoo Code) for v0.1. Their format is deliberately shaped —…
- [Model profiles artifact](tickets/004-model-profiles-artifact.md): One authoritative `MODEL-PROFILES.md` at repo root, plus a single `models:` line in skill front-matter.
- [Build the budget checker](tickets/005-build-budget-checker.md): Both: a skill that teaches the ceiling and the subtraction test, and a small `tools/budget-check` tool.
- [Reflection protocol derives from retro](tickets/006-reflection-protocol-derives-from-retro.md): Derive. The lab's protocol is a documented extension of `.agents/skills/retro/SKILL.md`, taken as the seed. The user's own framing: "the skills can use retro…
- [Reflection case schema](tickets/007-reflection-case-schema.md): YAML front-matter plus free-form body, at `logs/NNNN-slug.md`. Front-matter carries the countable fields; the body carries the narrative.
- [Tracker is local markdown](tickets/008-tracker-local-markdown.md): Local-markdown tracker under `issues/`.
- [v0.1 deliverable inventory](tickets/009-v0-1-inventory.md): Accepted as proposed, with one addition: a worked case.
- [Two-stage extraction](tickets/010-two-stage-extraction.md): Two-stage: a cheap mechanical extraction pass feeding a judgement pass.
- [skills/ and .agents/skills/ boundary](tickets/011-skills-directory-boundary.md): Draw a boundary by rule; do not dedupe.
- [LangGraph harness is research-only](tickets/012-langgraph-harness-research-only.md): Research only, no build. A research ticket (019) surveys build-vs-reuse and produces a recommendation. Construction is ruled out of scope on the map.
- [issues/ tracker layout](tickets/013-issues-tracker-layout.md): Filenames: zero-padded three-digit id plus a kebab slug. Order is legible to humans.
- [English artifacts](tickets/014-english-artifacts.md): English for all committed artifacts: README, skills (`SKILL.md` and references), modes, templates, issue titles and bodies, tool output.
- [Scenario sourcing](tickets/015-scenario-sourcing.md): Both, in sequence: a seeded synthetic set now, mined real-failure scenarios as they accumulate.
- [Profile seeding](tickets/016-profile-seeding.md): Only models actually being run, with unmeasured fields marked `unknown`.
- [Dispatch rule and output field](tickets/017-dispatch-rule.md): Test in this fixed order, stop at the first match. The user's framing: tool first, then skill, and a mode only when a composite assembly is required.
- [Done means a walkable demo](tickets/018-done-definition.md): A walkable demo, all four conditions true
- [Research harness build vs reuse](tickets/019-research-harness-build-vs-reuse.md): Recommendation: build the automated harness on LangGraph/LangChain with local Ollama models when that effort starts. For v0.1 the loop stays manual and…
- [Build tools/log-extract](tickets/020-build-log-extract.md): `tools/log-extract` is implemented: single-file Python, standard library only (`argparse`, `re`, `sys`, `pathlib`), streaming binary line scan. Usage
- [Build tools/budget-check](tickets/021-build-budget-check.md): `tools/budget-check` is implemented: single-file Python, standard library only (`argparse`, `re`, `sys`, `pathlib`).
- [Author the templates](tickets/022-author-templates.md): All four templates exist under `templates/`
- [Rewrite README with Goals Roadmap and loop](tickets/023-rewrite-readme.md): Rewrote `README.md` as the repository's public face, 54 lines, with the six required sections
- [Seed MODEL-PROFILES.md](tickets/024-seed-model-profiles.md): Created `MODEL-PROFILES.md` at repo root with the three seed rows from tickets 004 and 016, in English, lean and factual.
- [Author session-retro skill](tickets/025-author-session-retro.md): Authored the centrepiece reflection protocol at `skills/session-retro/SKILL.md`, derived from upstream `.agents/skills/retro/SKILL.md` (ticket 006) rather than…
- [Author context-budget skill](tickets/026-author-context-budget.md): Authored `skills/context-budget/SKILL.md`: the instruction-ceiling model extracted from `logs/instructions.md`, compressed into rules rather than copied as…
- [Author agent-md-authoring skill](tickets/027-author-agent-md-authoring.md): Authored `skills/agent-md-authoring/SKILL.md`: the CLAUDE.md/AGENTS.md authoring guidance extracted from `logs/research_AGENTS.md`, compressed into an…
- [Author skill-portability skill](tickets/028-author-skill-portability.md): Authored `skills/skill-portability/SKILL.md` in English (ticket 014), following `templates/skill-template/SKILL.md`.
- [Author eval-scenario-runner skill and seed corpus](tickets/029-author-eval-scenario-runner.md): Authored `skills/eval-scenario-runner/SKILL.md` from `templates/skill-template/SKILL.md` and seeded the scenario corpus under `scenarios/`. English only…
- [Author the four modes](tickets/030-author-modes.md): Authored all four modes under `modes/` per the ticket 009 inventory and `templates/mode-template/MODE.md`, English only (ticket 014), each with front-matter…
- [Produce worked case 0001](tickets/031-produce-worked-case-0001.md): Worked case 0001 produced end-to-end from the only archived transcript in `logs/`, `logs/roo_task_dec-13-2026_2-44-15-pm.md` (`ai-legal-assistant`, Zoo Code…
- [Verify the walkable demo](tickets/032-verify-walkable-demo.md): Verified 2026-12-28 against the generated deliverables from tickets 020–031. Result: Condition 1 PASS, Condition 2 FAIL (partial), Condition 3 PASS, Condition…
- [Generate issues README index](tickets/033-generate-issues-index.md): Chose the script option: `issues-index`, a stdlib-only module at `utils/src/agent_reflection_lab/issues_index.py`, wired as a `uv` console script in…
- [Write GLOSSARY.md for the lab](tickets/034-write-glossary.md): Created `GLOSSARY.md` at repo root with 12 terms defined in one or two sentences each, grounded in the repository's actual artifacts and closed decisions (002…
- [Add repo AGENTS.md navigation pointer](tickets/035-add-agents-md.md): Updated `AGENTS.md` at repo root per the ticket's Content list and `skills/agent-md-authoring`: 30 lines, pointers only, English.
