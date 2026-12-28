<!-- generated: regenerate after any ticket status change -->

# Agent Reflection Lab — tracker index

Map: [Agent Reflection Lab — way to v0.1](wayfinder-map.md). Destination: a published, walkable v0.1 system where one raw transcript becomes one shipped artifact, reproducible by a stranger from the README alone.

Generated file. Do not edit by hand; regenerate from ticket front-matter.

## Frontier — open, unblocked, unclaimed

| id | ticket | type |
|---|---|---|
| 021 | [Build tools/budget-check](tickets/021-build-budget-check.md) | task |
| 022 | [Author the templates](tickets/022-author-templates.md) | task |
| 024 | [Seed MODEL-PROFILES.md](tickets/024-seed-model-profiles.md) | task |
| 033 | [Generate issues README index](tickets/033-generate-issues-index.md) | task |
| 034 | [Write GLOSSARY.md for the lab](tickets/034-write-glossary.md) | task |

## Blocked — open, waiting

| id | ticket | waits on |
|---|---|---|
| 023 | [Rewrite README with Goals Roadmap and loop](tickets/023-rewrite-readme.md) | Author the templates; Seed MODEL-PROFILES.md |
| 025 | [Author session-retro skill](tickets/025-author-session-retro.md) | Author the templates; Seed MODEL-PROFILES.md |
| 026 | [Author context-budget skill](tickets/026-author-context-budget.md) | Build tools/budget-check; Author the templates |
| 027 | [Author agent-md-authoring skill](tickets/027-author-agent-md-authoring.md) | Author the templates |
| 028 | [Author skill-portability skill](tickets/028-author-skill-portability.md) | Seed MODEL-PROFILES.md |
| 029 | [Author eval-scenario-runner skill and seed corpus](tickets/029-author-eval-scenario-runner.md) | Author the templates; Seed MODEL-PROFILES.md |
| 030 | [Author the four modes](tickets/030-author-modes.md) | Author the templates |
| 031 | [Produce worked case 0001](tickets/031-produce-worked-case-0001.md) | Author session-retro skill; Build tools/budget-check |
| 032 | [Verify the walkable demo](tickets/032-verify-walkable-demo.md) | Build tools/budget-check; Author the templates; Rewrite README with Goals Roadmap and loop; Seed MODEL-PROFILES.md; Author session-retro skill; Author context-budget skill; Author agent-md-authoring skill; Author skill-portability skill; Author eval-scenario-runner skill and seed corpus; Author the four modes; Produce worked case 0001 |
| 035 | [Add repo AGENTS.md navigation pointer](tickets/035-add-agents-md.md) | Rewrite README with Goals Roadmap and loop; Write GLOSSARY.md for the lab |

## Closed — decisions so far

- [Destination is a walkable v0.1 system](tickets/001-destination-walkable-v0-1.md): not spec-only or tool-only; credibility needs one demonstrated loop.
- [Portability means model portability](tickets/002-portability-means-model-portability.md): parameter class, context, vendor — not harness.
- [Hybrid harness, adapter-ready](tickets/003-hybrid-harness-adapter-ready.md): manual playbooks now, LangGraph-compatible format.
- [Model profiles artifact](tickets/004-model-profiles-artifact.md): one authoritative profiles file, a single `models:` line per skill.
- [Build the budget checker](tickets/005-build-budget-checker.md): the ceiling is unfalsifiable by eye.
- [Reflection protocol derives from retro](tickets/006-reflection-protocol-derives-from-retro.md): extend the upstream seed, do not fork.
- [Reflection case schema](tickets/007-reflection-case-schema.md): front-matter fields plus free-form body.
- [Tracker is local markdown](tickets/008-tracker-local-markdown.md): `issues/` with front-matter blocking, no remote.
- [v0.1 deliverable inventory](tickets/009-v0-1-inventory.md): 5 skills, 4 modes, 4 templates, 2 tools, README, profiles, one case.
- [Two-stage extraction](tickets/010-two-stage-extraction.md): mechanical chunking then judgement; 23k lines cannot be read whole.
- [skills/ and .agents/skills/ boundary](tickets/011-skills-directory-boundary.md): vendor copy versus lab output, by rule not cleanup.
- [LangGraph harness is research-only](tickets/012-langgraph-harness-research-only.md): survey and recommend, do not build.
- [issues/ tracker layout](tickets/013-issues-tracker-layout.md): numbered ticket files, generated index.
- [English artifacts](tickets/014-english-artifacts.md): mixed language burns instruction budget.
- [Scenario sourcing](tickets/015-scenario-sourcing.md): seeded synthetic set, then mined from real failures.
- [Profile seeding](tickets/016-profile-seeding.md): only models actually run; `unknown` is honest.
- [Dispatch rule and output field](tickets/017-dispatch-rule.md): tool, then skill, then mode, then none.
- [Done means a walkable demo](tickets/018-done-definition.md): inventory, case 0001, clean budget, README sufficiency.
- [Research harness build vs reuse](tickets/019-research-harness-build-vs-reuse.md): LangGraph/LangChain + local Ollama models later; v0.1 manual.
- [Build tools/log-extract](tickets/020-build-log-extract.md): stdlib-only segmenter/indexer; 272-line index, byte-exact slices.
