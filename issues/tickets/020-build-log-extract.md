---
id: 020
title: Build tools/log-extract
status: open
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: null
---

## Question

Mechanical stage-1 extraction for raw session transcripts must exist before any reflection case can be produced from an archived log (tickets 010, 007).

Reference input: `logs/roo_task_dec-13-2026_2-44-15-pm.md`, 23,228 lines, a Roo task transcript.

## What to build

`tools/log-extract` — a single-file Python script, standard library only, no dependencies.

Responsibilities (mechanical only, no judgement):

1. **Chunk** the transcript by detected turn boundaries (user message, assistant message, tool call, tool result, environment block) into numbered, line-ranged segments.
2. **Index** every tool call: name, target path or command, line range, and an approximate token cost.
3. **Count** signals that indicate struggle: repeated edits to one file, repeated failed commands (non-zero exit or error text), repeated reads of the same file, context dumps (`environment_details` blocks) and their size, and turns where no tool was called.
4. **Emit** a `--index` report: a compact Markdown outline with segment ids and line ranges, designed to be read by a model instead of the transcript.
5. **Emit** a `--slice <segment-id>` mode that prints one segment's raw lines, so the reflection pass can zoom without re-reading the file.

Explicitly out of scope: classifying failures, judging quality, writing case files. Those are stage 2 (ticket 025).

## Acceptance

- Runs on the 23k-line reference input in one pass without loading it whole into memory problems.
- `--index` output for that file is under ~300 lines and every tool call is accounted for.
- `--slice` output for any segment id reconstructed from `--index` matches the source lines exactly.
- No third-party imports.
