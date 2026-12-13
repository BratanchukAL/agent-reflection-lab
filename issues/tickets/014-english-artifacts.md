---
id: 014
title: English artifacts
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

Which language do committed artifacts use, given that the README and upstream skills are English while the Goals draft and several `logs/` notes are Russian?

## Resolution

**English for all committed artifacts**: README, skills (`SKILL.md` and references), modes, templates, issue titles and bodies, tool output.

Russian permitted only in:

- Raw `logs/` input material (source articles, transcripts).
- Chat conversation.

Rationale: a `SKILL.md` is read into an agent's context and is subject to the instruction budget documented in `logs/instructions.md`. Mixed-language body text spends tokens on translation overhead and breaks keyword matching against upstream English skills. The user's Russian Goals draft is translated into the README, not discarded.

Rejected: bilingual artifacts (doubles the budget cost of every skill); Russian-first (cuts the repository off from the upstream skills ecosystem it borrows from).
