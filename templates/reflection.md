---
# Copy this whole file into logs/NNNN-slug.md and replace every <angle-bracket> value.
id: <NNNN>
title: <short descriptive name>
date: <YYYY-MM-DD>
source_project: <repository the session came from, or "local">
harness: <zoo-code | claude-code | cursor | other>
model_profile: <key into MODEL-PROFILES.md>
task: <one line: what was attempted>
failure_class: <navigation | instruction_overload | tool_economy | hallucination | scope | none>
hypothesis: <one line: what change would prevent recurrence>
output: <tool | skill | mode | none>
artifact: <path to the produced artifact, or null>
checklist: [<acceptance criterion>, <acceptance criterion>]
replay: <pass | fail | not_run>
status: <draft | validated | archived>
---

# Reflection case <NNNN> — <title>

For: recording one reflection case at `logs/NNNN-slug.md`.
Not for: raw transcripts or source articles; leave those untouched in `logs/`.

## Transcript pointer

<path to the raw transcript, plus the `log-extract` index segment ids that carry the evidence>

## Observations

<what happened, tied to segment ids; no conclusions yet>

## Evidence

<quotes or direct observations from the transcript that support the finding>

## Decision rationale

<the dispatch verdict in tool -> skill -> mode -> none order, and why earlier options were rejected>

## Open questions

<what remains unknown or untested>
