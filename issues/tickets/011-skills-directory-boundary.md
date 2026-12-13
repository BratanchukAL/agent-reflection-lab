---
id: 011
title: skills/ and .agents/skills/ boundary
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

The root `skills/` partially duplicates `.agents/skills/` and contains two unreadable folders (`skills/retro/`, `skills/wayfinder/` — both missing `SKILL.md`). Fix and dedupe, draw a boundary, or ignore?

## Resolution

**Draw a boundary by rule; do not dedupe.**

- `.agents/skills/` — **upstream vendor copy** of the superpowers set. Read-only for this lab. Never edited here.
- `skills/` — **the lab's own output**. Every skill authored by a reflection case lands here.

The unreadable `skills/retro/` and `skills/wayfinder/` folders are leftovers of a partial copy and are resolved by the naming consequence below, not by repair.

Naming consequence: the lab's derived skill is named `session-retro`, not `retro`, so it is never confused with the upstream seed (ticket 006). Its upstream origin is declared in its front-matter.

Rejected:

- **Fix and dedupe** — a cleanup whose payoff is zero if `skills/` proves not load-bearing, and it risks clobbering upstream files agents actually load.
- **Ignore** — leaves two directories with the same name and different contracts; every future contributor guesses.

Documented in the map's Notes and in the README directory section.
