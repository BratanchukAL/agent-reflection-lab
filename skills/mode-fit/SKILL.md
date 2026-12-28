---
name: mode-fit
description: Resolves a conflict between a loaded skill's requirements and the active mode's prohibitions by naming the conflict and handing off or switching mode before doing the work. Invoke when a skill's setup or steps demand a tool, file read, command, or write the active mode forbids.
models: [deepseek-v4.1-flash]
origin: none
---

# mode-fit

For: resolving a capability conflict between a loaded skill and the active mode's prohibitions.
Not for: a mode (composite stance) or a tool (deterministic script); see the dispatch rule.

## Purpose

For: the repeatable rule that stops an agent from looping when a skill requires what its mode forbids.
Not for: redefining what a mode may do; modes own their prohibitions and handoff sections.

## When to use

- A loaded skill's setup or a step requires a capability the current mode's prohibitions forbid.
- The agent has spent more than one turn weighing "the skill says X, but my mode says Y".

## Steps

1. **Name the conflict once.** State the exact skill requirement and the exact mode prohibition in one or two lines, naming the file, command, or tool involved.
2. **Stop reasoning around it.** Do not improvise a workaround, silently drop the skill step, or delegate the whole task as a substitute for deciding.
3. **Choose the smallest move:** hand off only the conflicting step to a mode that can do it, or request a mode switch for the whole task when the conflict spans every step of the skill.
4. **Ask once when the scope is ambiguous.** If both moves are plausible, ask one precise question before acting rather than guessing twice.
5. **Record the decision.** Leave a one-line note of what was handed off or switched and why, so the next turn does not re-litigate the conflict.

## Boundaries

- Never stand in for the human's decision when the scope is genuinely ambiguous; ask once.
- Never invent a capability the mode does not have to work around a prohibition.
- If the mode cannot switch or delegate, stop and report the conflict rather than looping.

## References

- `MODEL-PROFILES.md` — the observed session records this failure mode for `deepseek-v4.1-flash`
- `modes/` — mode prohibitions and handoff sections
- `logs/0001-mode-conflict-handoff.md` — the case that dispatched this skill
- `issues/tickets/017-dispatch-rule.md` — why the fix is a skill, not a mode or tool
