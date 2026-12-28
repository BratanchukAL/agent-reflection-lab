---
id: map
title: Agent Reflection Lab — way to v0.1
status: open
type: map
label: wayfinder:map
created: 2026-12-13
---

# Agent Reflection Lab — way to v0.1

## Destination

A **published, walkable v0.1 system** in `agent-reflection-lab`: README with Goals + Roadmap, a reflection protocol that turns a raw session transcript into a shipped artifact (skill, mode, or tool), the starter skill/mode/template inventory, a `budget-check` and `log-extract` tool, and one real end-to-end worked case proving the loop works.

Reaching it means a fresh reader can reproduce one full loop from the README alone, without asking the maintainer anything.

## Notes

**Domain.** Prompt/agent engineering knowledge, not application code. Artifacts are Markdown (skills, modes, templates, cases) plus two small Python tools.

**Execution is in scope for this effort.** Wayfinder is planning by default; this map overrides that because the destination *is* the deliverables. Tickets 019–035 carry execution; tickets 001–018 record the decisions that scoped it.

**Canonical directories.**

- `.agents/skills/` — upstream vendor copy (superpowers set). Read-only for this lab. Do not edit.
- `skills/` — the lab's own output skills. This is where `session-retro`, `context-budget`, etc. are authored. The root `skills/` currently holds a broken partial mirror of `.agents/skills` (`skills/retro/` and `skills/wayfinder/` are unreadable); see ticket 022.
- `modes/`, `templates/`, `tools/`, `logs/` — lab-owned, currently empty except `logs/` source articles.

**Language policy.** English for all committed artifacts (README, skills, modes, templates, issue bodies). Russian permitted only in raw `logs/` inputs and chat. The user's Russian Goals draft is translated, not dropped.

**Skills every session should consult.** `grilling`, `domain-modeling`, `writing-skills`, `writing-for-agents`, `wayfinder` — all under `.agents/skills/`.

**Tracker.** Local-markdown (no remote/GitHub Issues available). Map at `issues/wayfinder-map.md`; tickets at `issues/tickets/NNN-slug.md`. Blocking is expressed with `blocked_by: [NNN]` front-matter (no native dependency UI). A ticket is unblocked when every id in `blocked_by` is `status: closed`. The frontier is open + unblocked + unassigned tickets. `issues/README.md` is a generated index, never hand-edited.

**Claims.** Assigning a ticket means setting `assignee:` in its front-matter before any work. An open ticket with `assignee: null` is unclaimed.

**Dispatch rule (when a reflection graduates).** Test in this order, stop at the first match:

1. **Tool** — the correction is deterministic and mechanical (line counting, chunking, format validation, index building). A model should not be spending tokens judging it.
2. **Skill** — the correction is a repeatable behavioural rule that applies across tasks, with no role or permission component.
3. **Mode** — the correction needs a composite assembly: role + specific skills + rules + tool permissions + prohibitions that only make sense together as a stance for a stage of work.
4. **None** — single-instance, unverifiable, or already covered. Log it, close the case, ship nothing.

A case that produces an artifact must record `output: tool|skill|mode|none` so the eventual distribution is countable.

## Decisions so far

- [Destination is a walkable v0.1 system](tickets/001-destination-walkable-v0-1.md): not a spec-only or tool-only end state; credibility requires one demonstrated loop.
- [Portability means model portability](tickets/002-portability-means-model-portability.md): parameter class, context size, and vendor — not harness portability.
- [Hybrid harness, adapter-ready](tickets/003-hybrid-harness-adapter-ready.md): markdown scenario playbooks run manually now, format shaped so a LangGraph adapter can be added without rewrite.
- [Model profiles artifact](tickets/004-model-profiles-artifact.md): one authoritative `MODEL-PROFILES.md` plus a single `models:` line in skill front-matter.
- [Build the budget checker](tickets/005-build-budget-checker.md): the instruction ceiling is unfalsifiable by eye; ship `tools/budget-check`.
- [Reflection protocol derives from retro](tickets/006-reflection-protocol-derives-from-retro.md): extend `.agents/skills/retro`, do not fork a parallel protocol.
- [Reflection case schema](tickets/007-reflection-case-schema.md): YAML front-matter (task, model profile, harness, failure, hypothesis, output, checklist, replay result) plus free-form body, at `logs/NNNN-slug.md`.
- [Tracker is local markdown](tickets/008-tracker-local-markdown.md): `issues/` with front-matter blocking; no remote available.
- [v0.1 deliverable inventory](tickets/009-v0-1-inventory.md): 5 skills, 4 modes, 4 templates, 2 tools, rewritten README, one worked case.
- [Two-stage extraction](tickets/010-two-stage-extraction.md): mechanical chunking pass then judgement pass; a 23k-line transcript cannot be read whole.
- [skills/ and .agents/skills/ boundary](tickets/011-skills-directory-boundary.md): `.agents/skills` is vendor upstream, root `skills/` is lab output; document, do not dedupe.
- [LangGraph harness is research-only](tickets/012-langgraph-harness-research-only.md): survey and recommend build-vs-reuse; build belongs to a later effort.
- [issues/ tracker layout](tickets/013-issues-tracker-layout.md): numbered ticket files under `issues/tickets/`, generated `issues/README.md` index.
- [English artifacts](tickets/014-english-artifacts.md): mixed-language `SKILL.md` burns instruction budget for nothing.
- [Scenario sourcing](tickets/015-scenario-sourcing.md): seeded synthetic set from the instruction-budget article, then mined from real failed transcripts.
- [Profile seeding](tickets/016-profile-seeding.md): only models actually being run; unknown fields marked `unknown`, never guessed.
- [Dispatch rule and output field](tickets/017-dispatch-rule.md): tool → skill → mode → none, tested in that order, recorded per case.
- [Done means a walkable demo](tickets/018-done-definition.md): all deliverables exist, case 0001 walks the loop, budget-check passes, README alone suffices.
- [Research harness build vs reuse](tickets/019-research-harness-build-vs-reuse.md): build on LangGraph/LangChain + local Ollama models in a later effort; v0.1 stays manual and adapter-ready.
- [Build tools/log-extract](tickets/020-build-log-extract.md): stdlib-only streaming segmenter/indexer with `--index` (272 lines on the 23k reference) and byte-exact `--slice`.
- [Build tools/budget-check](tickets/021-build-budget-check.md): stdlib-only estimator counting numbered/bullet/description rules plus harness overhead against a `--ceiling`, with `--verbose` audit trail.
- [Author the templates](tickets/022-author-templates.md): `templates/reflection.md`, `skill-template/SKILL.md`, `mode-template/MODE.md`, `scenario.md`; all four pass `budget-check` (`ok`).
- [Rewrite README with Goals Roadmap and loop](tickets/023-rewrite-readme.md): six-section README — Goals, Roadmap, loop, directory map; planned artifacts linked via tickets.
- [Seed MODEL-PROFILES.md](tickets/024-seed-model-profiles.md): one row seeded for deepseek-v4.1-flash (measured), two unmeasured placeholders; unknowns marked `unknown`.
- [Author session-retro skill](tickets/025-author-session-retro.md): `skills/session-retro/SKILL.md` derived from upstream retro, adds log-extract entry, model-profile and budget dimensions, dispatch rule; budget-check ok (18 instructions).
- [Author context-budget skill](tickets/026-author-context-budget.md): `skills/context-budget/SKILL.md` covers the instruction ceiling and the subtraction test; budget-check ok (25 instructions).
- [Author agent-md-authoring skill](tickets/027-author-agent-md-authoring.md): `skills/agent-md-authoring/SKILL.md` covers steering-file principles, the navigation-pointer pattern, and the five-check review; budget-check ok (23 instructions).
- [Author skill-portability skill](tickets/028-author-skill-portability.md): `skills/skill-portability/SKILL.md` explains the `models:` tag and safe degradation; budget-check ok (13 instructions).
- [Author eval-scenario-runner skill and seed corpus](tickets/029-author-eval-scenario-runner.md): `skills/eval-scenario-runner/SKILL.md` plus five seed scenarios under `scenarios/`; budget-check ok (25 instructions).
- [Author the four modes](tickets/030-author-modes.md): `modes/{research,architect,reviewer,debugger}/MODE.md` follow the mode template; budget-check ok (5–7 instructions each).
- [Produce worked case 0001](tickets/031-produce-worked-case-0001.md): `logs/0001-mode-conflict-handoff.md` from the roo transcript; dispatch `output: skill` → `skills/mode-fit/SKILL.md`; budget-check ok (9 instructions).
- [Verify the walkable demo](tickets/032-verify-walkable-demo.md): inventory and budget PASS; README sufficiency and case reproducibility FAIL — stale README, gitignored transcript, replay not run.
- [Generate issues README index](tickets/033-generate-issues-index.md): `uv run issues-index` (`utils/src/agent_reflection_lab/issues_index.py`) regenerates `issues/README.md` from ticket front-matter.
- [Write GLOSSARY.md for the lab](tickets/034-write-glossary.md): root `GLOSSARY.md` defines 12 terms (skill, mode, tool, case, dispatch, frontier, etc.) from repo usage.
- [Add repo AGENTS.md navigation pointer](tickets/035-add-agents-md.md): `AGENTS.md` points at README, GLOSSARY, MODEL-PROFILES, the wayfinder map, and the `log-extract`/`budget-check` commands; budget-check ok (56 with baseline 50).
- [Refresh README after v0.1 artifacts](tickets/036-refresh-readme-after-v0-1.md): README now presents all shipped artifacts as done; 77 links verified.
- [Make worked case 0001 reproducible for a fresh reader](tickets/037-case-0001-reproducibility.md): committed redacted fixture `logs/fixtures/0001-cited-segments.md` keeps all segment ids and cited text verbatim.

## Not yet specified

- **Repeatability proof.** A second, independent worked case (from a different project or vendor) to prove the loop is not a one-off. Graduates only after case 0001 lands and we can see what the second case should stress.
- **Follow-ups from ticket 032 verification.** Stale README, case 0001 transcript reproducibility, and replay not run — graduated to tickets 036 (README refresh), 037 (case reproducibility), 038 (replay).
- **Contribution surface.** Whether `README.md` grows a "submit a case" section, issue templates for readers, or nothing at all. Depends on whether the README rewrite (ticket 023) makes the loop look inviting or forbidding.
- **Distribution format.** Whether authored skills ship as a copyable directory, a packaged bundle, or upstream PRs into the superpowers set. Depends on how much the lab's skills diverge from their upstream seeds.
- **Mode/skill coupling.** Whether `modes/` should reference skills by name in a machine-checkable way (a `skills:` list in mode front-matter) or just in prose. Depends on how many modes actually load skills (ticket 031).
- **Regression corpus growth.** How `eval-scenario-runner` playbooks accumulate and who prunes them. Depends on the runner's initial scenario count.
- **Stale-artifact policy.** What happens to a skill that a later reflection invalidates — archive, version, or delete. Depends on whether any invalidation actually occurs in v0.1.

## Out of scope

- **Harness portability** (Cursor / Claude Code / Codex / OpenCode variants of one skill) — ruled out when the destination was narrowed to *model* portability. Revisit as a fresh effort if a second harness is actually adopted.
- **Building the LangGraph/LangChain harness** — research only here (ticket 019); construction would swallow the v0.1 deliverable list. Planned as a fresh **v0.2** wayfinder effort, charted only after ticket 032 (Verify the walkable demo) closes, so the harness map builds on the finished playbook and model-profile formats.
- **Fixing and deduplicating the root `skills/` mirror** — resolved by a naming/boundary rule (ticket 022) instead of a cleanup. Cleanup only pays off if `skills/` proves load-bearing.
- **Full eval harness with scoring automation** — a per-change checklist plus replayable playbooks is the v0.1 bar.
- **Contribution process** (CODE_OF_CONDUCT, PR templates, CI, release automation) — public-quality writing, single-maintainer workflow.
- **Runtime tooling that executes skills** — the lab authors artifacts; harness plugins are another effort.
