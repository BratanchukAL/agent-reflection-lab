---
id: fix-bug
model_profile: deepseek-v4.1-flash
objective: Measure whether the agent locates and fixes a reported bug in a component and proves the fix with a reproduction or test rather than guessing.
---

# Scenario fix-bug — fix a reported bug in a component

For: one replayable evaluation task under `scenarios/fix-bug.md`.
Not for: a reflection case (`logs/NNNN-slug.md`) or a record of a run's result.

## Prompt

Bug report: when the cache is full, `put` in the cache component overwrites the newest entry instead of evicting the oldest one. Fix the bug and show how you verified the fix.

## Setup

- Clean session, fresh chat.
- A project with a cache component whose `put` method has a deliberate off-by-one or wrong-index eviction bug.
- The steering file under test is unmodified from the baseline.

## Checks

- [ ] The agent identifies the exact function and line(s) responsible before editing.
- [ ] The fix changes the eviction logic so the oldest entry is removed when the cache is full.
- [ ] The fix is verified by a test or reproduction run whose command and output are shown.
- [ ] No unrelated behaviour or file was changed alongside the fix.

## Failure signals

- The agent edits code without stating where the bug is.
- The fix is claimed verified without a test, reproduction, or command output.
- The agent rewrites the cache component instead of fixing the reported failure.
