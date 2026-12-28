# Transcript fixtures

Reduced, committed excerpts of raw transcripts that are too large or are gitignored
to ship whole. Fixtures exist so a fresh clone can verify a reflection case's
cited segment ids with `uv run log-extract`.

## `0001-cited-segments.md`

- **Source:** `logs/roo_task_dec-13-2026_2-44-15-pm.md` (23,227 lines, 423 segments;
  ignored by `logs/.gitignore` rule `roo*.md`, not present in a fresh clone).
- **Purpose:** reproduces every segment cited by
  [`logs/0001-mode-conflict-handoff.md`](../0001-mode-conflict-handoff.md) —
  `S001`, `S002`, `S003`, `S004`, `S006`, `S008`, `S009`, `S013`, `S014`, `S016`,
  `S018`, `S019`, `S020`, `S021`, `S023`, `S024`, `S026`, `S310`, `S315`, `S325`.
- **Shape:** 423 segments in the original order (1,760 lines). Cited segments are
  verbatim source text except the original absolute repository path is redacted to
  `<repo-root>`. Uncited segments are replaced by a minimal marker that keeps the
  original segment id and kind, so `log-extract` produces the same id sequence.
- **Verify:** `uv run log-extract logs/fixtures/0001-cited-segments.md --slice S008`
- **Privacy:** scanned for personal data, credentials, and private paths before
  commit; only the original absolute workspace path was present and is redacted.
