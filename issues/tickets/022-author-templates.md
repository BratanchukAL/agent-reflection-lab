---
id: 022
title: Author the templates
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: null
---

## Question

Create the four templates so that every later artifact in this map is authored against a fixed shape rather than invented ad hoc.

## What to build

Under `templates/`:

1. **`reflection.md`** — the case schema from ticket 007: YAML front-matter block with every required key and inline comments explaining what belongs in each, then the body sections (transcript pointer, observations, evidence, decision rationale, open questions). Must be copy-pasteable into `logs/NNNN-slug.md`.
2. **`skill-template/SKILL.md`** — front-matter with `name`, `description`, `models` (ticket 004), `origin` (upstream seed, if derived), and the body skeleton: when to use, steps, boundaries, references. Keep it lean; the template itself must pass `budget-check`.
3. **`mode-template/MODE.md`** — front-matter with `name`, `description`, `skills` (list), `tools`, `prohibitions`, and body sections: stance, responsibilities, what this mode must not do, handoff.
4. **`scenario.md`** — evaluation playbook scaffold: `id`, `model_profile`, `objective`, `prompt` (the exact task text to paste), `setup` (preconditions), `checks` (the observable criteria, each stated as something a reviewer can answer yes/no), `failure_signals`.

Cross-cutting rules for all four:

- English only (ticket 014).
- Every template must state what it is for and what it is not for.
- No placeholder text that looks like real content; placeholders in angle brackets.

## Acceptance

- All four exist at the paths above.
- Each is under ~80 lines.
- `tools/budget-check` reports `ok` on `skill-template/SKILL.md` and `mode-template/MODE.md` (once ticket 021 lands; otherwise count by hand and record the number).
- A stranger can fill one in without opening another file.
