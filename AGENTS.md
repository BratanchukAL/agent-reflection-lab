# Agent Reflection Lab

Turns AI-agent session logs and edge cases into reusable skills, modes, and tools.

## Transcripts: index, then slice

`logs/` transcripts are huge, so read them through the extractor:
1. `uv run python tools/log-extract <transcript> --index` — read the outline.
2. `uv run python tools/log-extract <transcript> --slice S012` — pull one segment.

## Directory boundaries

- `.agents/skills/` — upstream vendor copy; read-only, never edit.
- `issues/` — local Markdown tracker; never hand-edit the generated [`issues/README.md`](issues/README.md).
- `logs/` — raw transcripts and source material.
- `tools/` — deterministic Python scripts.
- `skills/`, `modes/`, `templates/` — lab output shapes as they are authored.

## Where to look — read the relevant files before starting work

- [`README.md`](README.md) — what this is, goals, the loop.
- [`issues/wayfinder-map.md`](issues/wayfinder-map.md) — destination, decisions, scope.

## How to work

- Run every Python command through `uv run` (e.g. `uv run python script.py`) — use the project environment, not system `python`/`pip`.
- Put throwaway verification scripts in `./tmp`.
- Keep committed artifacts in English; Russian is for raw `logs/` inputs and chat.
