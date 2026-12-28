# Agent Reflection Lab

Turns AI-agent session logs and edge cases into reusable skills, modes, and tools. See [`README.md`](README.md).

## Transcripts: index, then slice

`logs/` transcripts are huge. Never read one whole; use `log-extract`: `uv run log-extract <transcript> --index` for the outline, then `--slice S012` for one segment.

## Directory boundaries

- `.agents/skills/` — vendor upstream, read-only.
- `issues/` — local Markdown tracker; regenerate [`issues/README.md`](issues/README.md), never hand-edit it.
- `logs/` — raw transcripts and source articles.
- `tools/` — agent-facing tool schemas.
- `utils/src/` — Python implementation modules (`.py`), built and run through `uv`.
- `skills/`, `modes/`, `templates/` — lab output.

## Where to look

- [`README.md`](README.md) — what this is, goals, the loop.
- [`GLOSSARY.md`](GLOSSARY.md) — shared vocabulary; one term, one meaning.
- [`MODEL-PROFILES.md`](MODEL-PROFILES.md) — model behaviour record; `unknown` is never guessed.
- [`issues/wayfinder-map.md`](issues/wayfinder-map.md) — destination, decisions, scope.

## How to work

- Run Python through `uv` (project env, not system `python`/`pip`).
- Check any artifact's instruction budget with `uv run budget-check <file>`.
- Put throwaway verification scripts in `./tmp`.
- Keep committed artifacts in English; Russian is for raw `logs/` inputs and chat.
