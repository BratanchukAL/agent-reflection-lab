---
id: 037
title: Make worked case 0001 reproducible for a fresh reader
status: closed
type: task
label: wayfinder:task
parent: map
blocked_by: []
assignee: alexeybratanchuk
created: 2026-12-28
closed: 2026-12-28
---

## Question

`logs/0001-mode-conflict-handoff.md` cites segments from `logs/roo_task_dec-13-2026_2-44-15-pm.md`, but `logs/.gitignore` ignores `roo*.md`, so the transcript is absent from a fresh clone. Decide and implement how a stranger can verify the case: options include committing a redacted/trimmed transcript, committing the cited segments, adding a bundled fixture, or documenting a retrieval procedure. Satisfy the destination requirement that a fresh reader reproduces the loop without asking the maintainer.

Constraints:

- Do not leak secrets or personal/private data; check the transcript for personal/private data first before committing any part of it.
- Segment ids `S001`–`S026` (and the cited `S310`, `S315`, `S325`) referenced in the case must remain checkable with `uv run log-extract` or an equivalent documented procedure.
- Prefer the smallest committed artifact that lets a stranger verify the evidence trail.

Acceptance:

- A fresh clone contains (or documents how to obtain) the evidence needed to reproduce the case's cited segments.
- The chosen option is recorded in the case file or README and linked from the case's transcript pointer.
- No private data is committed.

## Source material

- [`issues/tickets/032-verify-walkable-demo.md`](032-verify-walkable-demo.md) `## Resolution` defect 2 (condition 2/4 FAIL).
- [`logs/0001-mode-conflict-handoff.md`](../../logs/0001-mode-conflict-handoff.md) `## Transcript pointer`.
- [`logs/.gitignore`](../../logs/.gitignore) (`roo*.md`).

## Resolution

**Chosen option: commit a reduced transcript fixture** — [`logs/fixtures/0001-cited-segments.md`](../../logs/fixtures/0001-cited-segments.md), documented in [`logs/fixtures/README.md`](../../logs/fixtures/README.md) and linked from the case's `## Transcript pointer`. No `.gitignore` change was needed: only `roo*.md` is ignored, so the fixture path under `logs/fixtures/` is tracked by default.

The fixture keeps every segment id (`S001`–`S423`) and segment kind in original order, so `uv run log-extract logs/fixtures/0001-cited-segments.md --slice <id>` returns the cited ids. Cited segments (`S001`, `S002`, `S003`, `S004`, `S006`, `S008`, `S009`, `S013`, `S014`, `S016`, `S018`, `S019`, `S020`, `S021`, `S023`, `S024`, `S026`, `S310`, `S315`, `S325`) are verbatim source text except the original absolute repository path, redacted to `<repo-root>`. Uncited segments are replaced by a one-line placeholder marker that preserves the id and kind. Result: 423 segments, 1,760 lines, 73,725 bytes versus the 23,227-line, 1.45 MB raw transcript; the raw transcript remains ignored and local.

**Privacy check.** Before writing the fixture I scanned the full cited segment ranges and the candidate fixture with regexes for emails, credential assignments, private key blocks, `sk-`/`ghp-`/`xox-` tokens, JWTs, phone numbers, user home paths, and absolute paths. No secrets or personal data were found. One item was found and redacted: the original absolute Windows workspace path (`c:/Projects/CPS.ai/AIops/ai-legal-assistant` and variants) in `S002`, `S014`, `S026`, and `S315`; the post-build scan of the fixture reports 0 hits for all patterns including `CPS.ai`, `Projects/`, `Users/`, `email`, `secret_assign`, `sk_token`, `jwt`, `private_key`, `phone`.

**Verification performed.**

- `uv run python tmp/037_build_fixture.py` — fixture built; 423 source segments vs 423 fixture segments, all ids and kinds aligned.
- `uv run python tmp/037_verify_fixture.py` — for each of the 20 cited ids, `log-extract --slice` on the fixture equals the source slice after redaction; 20/20 OK; post-build privacy scan 0 hits.
- `uv run log-extract logs/fixtures/0001-cited-segments.md --index` — 1,760 lines, 423 segments, 84 tool calls, 83 results (1 error), 86 env blocks, 170 turns; the same structural counts as the raw transcript.
- `uv run log-extract logs/fixtures/0001-cited-segments.md --slice S016` and `--slice S021` — reproduce the quoted interruption and the "Делегируй Setup в CODE" denial exactly.
- `git check-ignore -v logs/fixtures/0001-cited-segments.md logs/fixtures/README.md` — both unignored (`git status --porcelain` shows `?? logs/fixtures/`).

**Files changed.**

- Created `logs/fixtures/0001-cited-segments.md` — reduced transcript fixture.
- Created `logs/fixtures/README.md` — fixture provenance, shape, verification command, privacy note.
- Modified `logs/0001-mode-conflict-handoff.md` — `## Transcript pointer` now states the raw transcript is ignored/local and points at the committed fixture as the fresh-clone verification path.
- Modified `README.md` — Roadmap row for worked case 0001 links the committed fixture instead of calling transcript retrieval open; all 78 links resolve (`uv run python tmp/check_readme_links.py`).
- Modified `issues/tickets/037-case-0001-reproducibility.md` — claim, close, resolution.

**Fresh-reader verification.** In a fresh clone with no raw transcript: open `logs/0001-mode-conflict-handoff.md`, follow `## Transcript pointer` to `logs/fixtures/0001-cited-segments.md`, and run `uv run log-extract logs/fixtures/0001-cited-segments.md --slice S008` (or any cited id). The `--index` outline gives the same 423-segment shape and the same 84 tool calls / 1 error result / 86 environment blocks that the case reports.
