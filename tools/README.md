# Agent tools

Agent-facing schemas for the lab's deterministic tools. Implementations live in [`utils/src/agent_reflection_lab/`](../utils/src/agent_reflection_lab/) and build through `uv`.

| schema | command | purpose |
|---|---|---|
| [`log-extract.json`](log-extract.json) | `uv run log-extract` | Index a large transcript, then slice one segment. |
| [`budget-check.json`](budget-check.json) | `uv run budget-check` | Measure instruction budget against a ceiling. |
| [`issues-index.json`](issues-index.json) | `uv run issues-index` | Regenerate the tracker index `issues/README.md` from ticket front-matter. |

Each schema describes the tool's inputs and the command an agent runs. The Python modules use `.py` extensions and are installed as console scripts from [`pyproject.toml`](../pyproject.toml).
