---
id: 034
title: Write GLOSSARY.md for the lab
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: alexeybratanchuk
created: 2026-12-13
closed: 2026-12-28
---

## Question

The lab's vocabulary is currently implicit and partly overloaded: "skill" means three different things depending on whether it is upstream, derived, or planned; "mode", "tool", "case", "reflection", "profile", and "scenario" each carry unstated boundaries. Write `GLOSSARY.md` at repo root so the README, the skills, and future cases use one language.

## Terms to define

Per the domain-modeling discipline, definitions are one or two sentences and contain no implementation detail.

1. **Skill** — a reusable behavioural instruction set an agent loads by name; carried in a `SKILL.md` with front-matter.
2. **Upstream skill** — a skill authored elsewhere and vendored into `.agents/skills/`, never edited here.
3. **Mode** — a composite stance: role, skill loadout, permissions, and prohibitions that only make sense together for one stage of work.
4. **Tool** — a deterministic executable step; preferred over a skill when the correction is mechanical.
5. **Reflection** — the act of analysing a session or transcript to identify a failure and a corrective hypothesis.
6. **Case** — the recorded artifact of one reflection, at `logs/NNNN-slug.md`, with front-matter and a dispatch verdict.
7. **Dispatch** — deciding a case's output: tool, skill, mode, or none, in that order.
8. **Model profile** — a named model class with its context, parameter class, and measured behaviour.
9. **Scenario** — a replayable evaluation task with yes/no checks and a named model profile.
10. **Frontier** — in the tracker, the set of open unblocked unclaimed tickets; in a session log, the point of struggle.
11. **Instruction budget** — the practical number of rules a model follows consistently.
12. **Worked case** — a case whose loop was carried all the way to a shipped artifact and a replay result.

If a term turns out to have two meanings in the repository (frontier does), either split it into two terms or pick one and rename the other at its source. Do not define one word twice.

## Acceptance

- `GLOSSARY.md` exists at repo root.
- Every term above is defined in one or two sentences.
- No definition contains implementation detail or file paths beyond a name.
- The README and `skills/session-retro` use the terms consistently with this file.

## Resolution

Created [`GLOSSARY.md`](../../GLOSSARY.md) at repo root with 12 terms defined in one or two sentences each, grounded in the repository's actual artifacts and closed decisions (002, 003, 004, 007, 009, 013, 017, 018).

- Terms defined: skill, upstream skill, mode, tool, reflection, case, dispatch, model profile, scenario, frontier, instruction budget, worked case.
- **Frontier disambiguation:** defined only as the tracker's open + unblocked + unassigned ticket set; the `param_class` `frontier` value is treated under model profile, and the "point of struggle" session sense is not used here. No word is defined twice.
- Verified the README and `skills/session-retro` use the terms consistently with the glossary; no source renames were required.
- Term count: 12.
