---
id: 031
title: Produce worked case 0001
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: [020, 025, 021]
assignee: null
created: 2026-12-13
closed: null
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
