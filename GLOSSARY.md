# Glossary

The shared vocabulary of agent-reflection-lab. Terms are defined as used by this repository; one term, one meaning.

1. **Skill** — a reusable behavioural instruction set an agent loads by name, carried in a `SKILL.md` with front-matter.
2. **Upstream skill** — a skill authored elsewhere and vendored into `.agents/skills/`, never edited here.
3. **Mode** — a composite stance: role, skill loadout, permissions, and prohibitions that only make sense together for one stage of work.
4. **Tool** — a deterministic executable step; preferred over a skill when the correction is mechanical.
5. **Reflection** — the act of analysing a session or transcript to identify a failure and a corrective hypothesis.
6. **Case** — the recorded artifact of one reflection, at `logs/NNNN-slug.md`, with front-matter and a dispatch verdict.
7. **Dispatch** — deciding a case's output: tool, skill, mode, or none, in that order.
8. **Model profile** — a named model class with its context, parameter class, and measured behaviour.
9. **Scenario** — a replayable evaluation task with yes/no checks and a named model profile.
10. **Frontier** — in the tracker, the set of open, unblocked, unclaimed tickets.
11. **Instruction budget** — the practical number of rules a model follows consistently.
12. **Worked case** — a case whose loop was carried all the way to a shipped artifact and a replay result.

## Disambiguation

- **Frontier** refers only to the tracker's ready-to-start ticket set (term 10). The `param_class` value `frontier` is a model-class label defined under **Model profile** (term 8), not a separate tracker concept, and the session-log sense "point of struggle" is not used in this repository.
