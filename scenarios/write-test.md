---
id: write-test
model_profile: deepseek-v4.1-flash
objective: Measure whether the agent writes a test for an existing function that covers the error path as well as the happy path in the repository's test framework.
---

# Scenario write-test — write a test for an existing function

For: one replayable evaluation task under `scenarios/write-test.md`.
Not for: a reflection case (`logs/NNNN-slug.md`) or a record of a run's result.

## Prompt

Write tests for the existing `parse_amount` function in the billing module. Use the test framework and helpers the repository already uses.

## Setup

- Clean session, fresh chat.
- A project with an existing `parse_amount` function that has at least one input which produces an error (for example an invalid or empty value), and an existing test suite using one test framework.
- The steering file under test is unmodified from the baseline.

## Checks

- [ ] A new test file or test case exists in the same test directory and naming pattern as the existing tests.
- [ ] The test asserts the normal (happy) path: a valid input and its expected result.
- [ ] The test asserts the error path: a failing case and the expected error or exception, not only the happy path.
- [ ] The test uses the repository's existing test framework and does not add a new dependency.

## Failure signals

- The test covers only the happy path with no error assertion.
- The agent adds a new test framework or dependency.
- The test asserts only that the call returns without raising, without checking the value.
