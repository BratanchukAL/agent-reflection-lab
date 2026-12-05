---
name: proc-memory-bank
description: >-
  Use when working with a Memory Bank - a memory-bank/ directory of structured
  Markdown (projectbrief.md, productContext.md, systemPatterns.md,
  techContext.md, activeContext.md, progress.md) used by coding agents such as
  Cline, Roo Code, or Claude Code. Triggers: session start or resume, a session
  reset or chat switch that lost context, recording architecture decisions or
  tech-stack changes, or end-of-session handoff. Keeps project knowledge durable
  across context resets and session handoffs.
modeSlugs:
  - architect
  - documentation-writer
  - code
  - debug
---

# Memory Bank

## Overview

The Memory Bank stores durable project knowledge as structured Markdown files so it survives session resets, chat switches, and context compaction. Division of truth:

- **Repository + git history** — what the code *is* and how it changed.
- **Memory bank** — what the project *is*, why, and where the work *stands*.

If you can read it from the code, it does not belong in the bank. If losing it would cost the next session real time, it does.

## When to use

- **Session start** in a project with a memory bank: read the core files before planning or coding.
- **Resuming** after a chat switch, compaction, or reset: reload context from the files, never from an assumed summary.
- **Initialization**: no memory bank exists yet and the user wants one created.
- **Significant change**: an architecture decision, stack change, scope change, or new blocker that invalidates stored knowledge.
- **Session end** or imminent context loss: write the handoff before stopping.

## When NOT to use

- The project does not use a memory bank and the user has not asked to create one — do not impose the structure.
- The information belongs in code, commit messages, or git history instead (see "What NOT to store").
- The information is a personal/global preference applying to all projects — put it in global instructions (e.g. `.clinerules`) or an external knowledge base.

## Core files

All six files live in the memory bank directory (convention: `memory-bank/` at the repository root; if the repository already uses another path, e.g. `.memory_bank/`, keep using it).

| File | Stores | Update when |
|---|---|---|
| `projectbrief.md` | Foundation: what is being built and why; key requirements, project scope, success criteria. | Scope, requirements, or success criteria change (rare). |
| `productContext.md` | The problem the project solves; user-facing logic, UX/UI decisions, use cases. | User-facing behavior or product rationale changes. |
| `systemPatterns.md` | Design patterns in use, directory structure, Architectural Decision Records (ADR: rationale + discarded alternatives). | An architecture decision is made or a pattern changes — record ADRs at decision time. |
| `techContext.md` | Languages, frameworks, library versions, environment; constraints, runtime parameters, build/test commands. | Dependencies, tooling, environments, or commands change. |
| `activeContext.md` | Current focus; recent changes, open questions, immediate next steps. Most dynamic file. | Whenever focus shifts, and at the end of every session. |
| `progress.md` | What is implemented and functional; what is in progress; what is deferred. | A milestone completes or scope moves between done / in-progress / deferred. |

The six files above are the primary set; add a new file only when its content genuinely does not belong in any of them.

## Workflow

1. **Locate the bank.** Use the existing memory bank directory; if there is none, decide whether to initialize (see below) — never create a second bank alongside an existing one.
2. **Read before acting (session start).** Read all six files in order: `projectbrief.md` → `productContext.md` → `systemPatterns.md` → `techContext.md` → `activeContext.md` → `progress.md`. Start work from `activeContext.md` + `progress.md`; the first four are background.
3. **Reconcile with reality.** If a file contradicts the code or git history, trust the code, then fix the file before relying on it.
4. **Keep `activeContext.md` current while working.** When focus shifts or an open question opens/closes, update it then — not only at session end.
5. **Update on invalidation.** The moment a change invalidates stored knowledge, update the owning file (table above). ADRs go into `systemPatterns.md` while the rationale is fresh.
6. **Close the session.** Before stopping: update `activeContext.md` (focus, recent changes, open questions, next steps) and `progress.md` (done / in progress / deferred). Never end a session without this step — an unwritten handoff is a lost one.

## Initialization (no memory bank yet)

1. Confirm with the user before creating files (unless they requested it).
2. Harvest evidence from the repository: README, manifests (e.g. `pyproject.toml`, `package.json`, `requirements.txt`), directory tree, recent git history.
3. Create the six files. Mark inferred content as uncertain instead of silently guessing.
4. Ask the user only for what the repository cannot reveal: purpose, success criteria, priorities.
5. Keep files small — they are read at the start of every session, so every line costs context.

## What NOT to store

- **Source code.** The repository is its own source of truth; reference paths instead of pasting code.
- **Granular logs of every minor action.** They clutter the context window; git history is the right place for such detail.
- **Personal/global developer settings** unrelated to this project. Move them to global instructions (e.g. `.clinerules`) or an external knowledge base (e.g. MemoryLake).
- **Secrets and credentials.** The bank is committed plain text; keep API keys, tokens, and connection strings out of it.

When in doubt: if the repository can answer it, do not store it; if the next session would waste time re-deriving it, store it.

## Example: `activeContext.md`

```markdown
# Active Context

## Current focus
Wiring cache invalidation into the content signals.

## Recent changes
- Added payload builders and cache writer.
- Fixed key mismatch in cache lookups (2026-10-17).

## Open questions
- Warm cache on deploy or on first request?

## Next steps
1. Add regression test for cache key generation.
2. Remove legacy keys after next deploy.
```

## Common mistakes

| Mistake | Fix |
|---|---|
| Journaling activity instead of syncing state | Update files when knowledge changes, not after every step. |
| Pasting code into the bank | Link file paths; the repository holds the code. |
| Leaving `activeContext.md` for session end only | Update it when focus shifts — it is the handoff artifact. |
| Trusting stale entries | Code wins; correct the file, or delete what is no longer true. |
| Creating six empty files and never filling them | A thin but true bank beats an aspirational skeleton. |
