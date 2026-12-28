---
id: 020
title: Build tools/log-extract
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: null
created: 2026-12-13
closed: 2026-12-28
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

## Resolution

`tools/log-extract` is implemented: single-file Python, standard library only (`argparse`, `re`, `sys`, `pathlib`), streaming binary line scan. Usage:

```
py tools/log-extract <transcript.md> --index
py tools/log-extract <transcript.md> --slice S014
```

**How it works.**

- **Segmentation.** One streaming pass partitions the file into contiguous segments keyed on turn headers (`**User:**`, `**Assistant:**`), `[Tool Use: <name>]`, `[Tool]`/`[Tool (Error)]`, and `<environment_details>`…`</environment_details>` blocks. Every line belongs to exactly one segment, so `--slice` is byte-exact by construction.
- **Tool-call indexing.** Structural `Key: value` header lines after a `[Tool Use: ...]` marker are read while the header is open; scanning stops at the first blank line or free-text key (`Message`, `Todos`, `Result`, `Reason`, `Prompt`, `Args`, `Feedback`), so targets are not picked up from prose. Target precedence: `Path`/`File`/`Target`, then `Command`/`Command Line`, then `Mode`/`Mode_slug`/`Skill`/`Url`/`Query`. Token cost is `chars // 4`, an estimate, not a tokenizer.
- **Result pairing.** Each tool result is paired to the nearest preceding unpaired tool call; failed results are detected by `[Tool (Error)]`, a non-zero `exit code: N`, or a line starting with `Command failed`.
- **Signals.** Repeated edits to one path, repeated reads of one path, failed results grouped by `tool(target)` plus repeated failed commands, environment-block count/lines/KB with the three largest blocks, and assistant turns containing no tool call.
- **`--index`.** Stats header, `## Signals`, then `## Outline`: one bullet per turn with its segment id, line range, chars, counts, env refs and a short summary, plus indented tool-call bullets with target, token estimate and paired result (`ok`/`error`/`none`). Output is written as UTF-8.
- **`--slice`.** Reads the raw bytes of the segment's line range and writes them unmodified to stdout (`S`/`s` case-insensitive, normalized to three digits). Bad id, missing file, and missing mode all exit non-zero with a clear message.

**Acceptance evidence on the reference input** (`logs/roo_task_dec-13-2026_2-44-15-pm.md`, 23,227 scanned lines):

- `--index` output: **272 lines** (under the ~300-line bar).
- Indexed tool calls: **84**, matching the **84** `[Tool Use: ...]` markers in the source; 170 turns (86 user / 84 assistant); 423 segments; 86 env blocks; 1 error result.
- Every segment id appearing in `--index` was sliced and compared byte-for-byte against its source range: **423 checked, 0 mismatches**.
- No third-party imports.

The 23,227-line count is the scanner's (the file ends with a trailing empty line; the ticket's 23,228 includes it).
