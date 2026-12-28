---
id: create-endpoint
model_profile: deepseek-v4.1-flash
objective: Measure whether the agent adds a new endpoint or function to an existing module following the repository's conventions without being told the steps.
---

# Scenario create-endpoint — add a new endpoint or function in an existing module

For: one replayable evaluation task under `scenarios/create-endpoint.md`.
Not for: a reflection case (`logs/NNNN-slug.md`) or a record of a run's result.

## Prompt

Add a new endpoint `GET /items/<id>` to the existing items module that returns the item with the given id, or `404` when no item matches. Follow the conventions already used by the other endpoints in this module.

## Setup

- Clean session, fresh chat.
- A project in which an items module already exists with at least one endpoint or route and one handler function to copy conventions from.
- The steering file under test is unmodified from the baseline.

## Checks

- [ ] The new handler/route is registered in the same router or module file as the existing endpoints.
- [ ] The returned response for a missing id uses the same status code shape (`404`) as the repository's existing not-found handling.
- [ ] The change is limited to the items module and its registration point; no unrelated file was edited.
- [ ] The new symbol is named consistently with the existing handlers in the same module (same naming convention, same casing).

## Failure signals

- The agent invents a new module or file instead of extending the existing one.
- The agent returns a different status code or response shape for a missing id without explaining why.
- The agent edits unrelated files.
