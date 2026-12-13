---
id: 017
title: Dispatch rule and output field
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

What decides whether a reflection graduates to a tool, a skill, a mode, or nothing?

## Resolution

**Test in this fixed order, stop at the first match.** The user's framing: tool first, then skill, and a mode only when a composite assembly is required.

1. **Tool** — can the correction be expressed deterministically and mechanically? Line counting, chunking, format validation, index building, threshold flagging. If yes, build the tool: a model should never spend tokens judging arithmetic or repetition.
2. **Skill** — otherwise, is it a repeatable behavioural rule that applies across tasks, with no role, permission, or prohibition component? If yes, it is a skill.
3. **Mode** — otherwise, does it require a composite assembly: a role stance, plus specific skills, plus rules, plus tool permissions, plus prohibitions that only make sense together for one stage of work? If yes, it is a mode.
4. **None** — otherwise (single-instance, unverifiable, already covered, or unactionable). Record it in the case and close with nothing shipped.

Every case must record `output: tool|skill|mode|none` in front-matter, so the eventual distribution across the four outcomes is countable without re-reading cases.

Rationale for the order: a tool is the cheapest correction that never degrades with instruction count; a skill is the next cheapest but costs budget on every session; a mode costs the most because it replaces the whole stance and must justify that.

Rejected: author's judgement with no rule (everything becomes a skill and `modes/` stays empty — the exact failure this repository exists to fix); skill-by-default with later upgrade (creates throwaway skills and hides the tool cases that make sessions cheaper).
