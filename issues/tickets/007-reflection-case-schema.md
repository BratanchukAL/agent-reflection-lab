---
id: 007
title: Reflection case schema
status: closed
type: decision
label: wayfinder:grilling
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: 2026-12-13
---

## Question

What is the shape of one reflection case, and where does it live?

## Resolution

**YAML front-matter plus free-form body, at `logs/NNNN-slug.md`.** Front-matter carries the countable fields; the body carries the narrative.

Required front-matter:

```yaml
id: 0001
title: <short descriptive name>
date: 2026-12-13
source_project: <repo the session came from, or "local">
harness: <zoo-code | claude-code | cursor | other>
model_profile: <key into MODEL-PROFILES.md>
task: <one line: what was attempted>
failure_class: <navigation | instruction_overload | tool_economy | hallucination | scope | none>
hypothesis: <one line: what change would prevent recurrence>
output: <tool | skill | mode | none>
artifact: <path to the produced artifact, or null>
checklist: [<acceptance criteria for the artifact>]
replay: <pass | fail | not_run>
status: <draft | validated | archived>
```

Free-form body sections: transcript pointer, observations, evidence, decision rationale, open questions.

Rejected:

- **Free-form only** — makes the `output` distribution and failure-class counts unmeasurable, so the README's metrics goal cannot be demonstrated.
- **Pure JSON/YAML records** — the case is the repository's public face; a wall of YAML is unreadable and kills the narrative value.

Existing logs in `logs/` (`instructions.md`, `research_AGENTS.md`) are *source articles*, not cases; they stay as research inputs.
