# Agent Reflection Lab

Turns AI-agent session logs and edge cases into reusable skills, modes, and tools.

## Transcripts: index, then slice

`logs/` transcripts are huge. Read one through `log-extract`:
1. `uv run log-extract <transcript> --index` — read the outline.
2. `uv run log-extract <transcript> --slice S012` — pull one segment.

## Directory boundaries

- `.agents/skills/` — vendor upstream, read-only.
- `issues/` — local Markdown tracker; regenerate [`issues/README.md`](issues/README.md), never hand-edit it.
- `logs/` — raw transcripts and source articles.
- `tools/` — agent-facing tool schemas.
- `utils/src/` — Python implementation modules (`.py`), built and run through `uv`.
- `skills/`, `modes/`, `templates/` — lab output.

## Where to look

- [`README.md`](README.md) — what this is, goals, the loop.
- [`issues/wayfinder-map.md`](issues/wayfinder-map.md) — destination, decisions, scope.
- [`tools/`](tools/) — schemas for `log-extract` and `budget-check`.

## How to work

- Run Python through `uv` (e.g. `uv run log-extract …`, `uv run budget-check …`); use the project environment, not system `python`/`pip`.
- Put throwaway verification scripts in `./tmp`.
- Keep committed artifacts in English; Russian is for raw `logs/` inputs and chat.
