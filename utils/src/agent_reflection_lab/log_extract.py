#!/usr/bin/env python3
"""log-extract — mechanical stage-1 extraction for raw agent session transcripts.

Standard library only. No judgement: this script chunks, indexes, and counts
signals so a reflection pass can read an outline instead of a 20k+ line file.

Usage:
    uv run log-extract <transcript.md> --index
    uv run log-extract <transcript.md> --slice S012
    python -m agent_reflection_lab.log_extract <transcript.md> --index

Heuristics (deliberately approximate and documented so nobody mistakes them
for a tokenizer or a parser):

- Token cost: segment characters // 4. An estimate, not a tokenizer.
- Turn boundaries: markdown bold headers ``**User:**`` and ``**Assistant:**``.
- Tool call: a line matching ``[Tool Use: <name>]`` (its ``Key: value`` lines
  are scanned on the fly for target fields such as Path, File, Command, Mode,
  Skill, Url, Query).
- Tool result: ``[Tool]`` or ``[Tool (Error)]``.
- Environment block: from ``<environment_details>`` through
  ``</environment_details>`` inclusive.
- Edit tools: write_to_file, apply_diff, edit, search_and_replace,
  insert_content.
- Read tools: read_file, read_file_lines.
- Failed result: ``[Tool (Error)]``, a non-zero ``exit code: N`` occurrence,
  or a line starting with ``Command failed``.
- "A turn with no tool call" means an Assistant turn that contains no
  ``[Tool Use: ...]`` segment.

Segments are a contiguous partition of the file: every source line belongs to
exactly one segment, so ``--slice`` output for any id is byte-exact against the
source range.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Line markers
# ---------------------------------------------------------------------------

RE_USER = re.compile(r"^\*\*User:\*\*$")
RE_ASSISTANT = re.compile(r"^\*\*Assistant:\*\*$")
RE_TOOL_USE = re.compile(r"^\[Tool Use: (.+)\]$")
RE_TOOL_RESULT = re.compile(r"^\[Tool\]$")
RE_TOOL_ERROR = re.compile(r"^\[Tool \(Error\)\]$")
RE_ENV_START = re.compile(r"^<environment_details>\s*$")
RE_ENV_END = re.compile(r"^</environment_details>\s*$")
RE_KEY_VALUE = re.compile(r"^([A-Za-z][A-Za-z0-9 _-]{0,40}):\s*(.*)$")
RE_EXIT_NONZERO = re.compile(r"exit code:\s*([1-9]\d*)", re.IGNORECASE)
RE_MARKER_ONLY = re.compile(
    r"^(\[Reasoning\]|---|\[Tool Use: .+\]|\[Tool( \(Error\))?\]|"
    r"<environment_details>|</environment_details>|</?user_message>|"
    r"<command[^>]*>|</command>)$"
)

EDIT_TOOLS = {
    "write_to_file",
    "apply_diff",
    "edit",
    "search_and_replace",
    "insert_content",
}
READ_TOOLS = {"read_file", "read_file_lines"}

PATH_KEYS = ("Path", "File", "Target")
COMMAND_KEYS = ("Command", "Command Line")
OTHER_TARGET_KEYS = ("Mode", "Mode_slug", "Skill", "Url", "Query")
# Tool parameters that start a free-text body. Everything after one of these
# is prose, not structural header, so target scanning stops there.
BLOB_KEYS = {"Message", "Todos", "Result", "Reason", "Prompt", "Args", "Feedback"}
RE_TURN_HEADER = re.compile(r"^\*\*(User|Assistant):\*\*$")


class Segment:
    """One contiguous line range of the transcript."""

    __slots__ = (
        "id",
        "kind",
        "start",
        "end",
        "chars",
        "name",
        "error",
        "kv",
        "summary",
        "turn_index",
        "tool_call",
        "tool_result",
        "header_open",
    )

    def __init__(self, kind: str, start: int) -> None:
        self.id = ""
        self.kind = kind
        self.start = start
        self.end = start
        self.chars = 0
        self.name = ""
        self.error = False
        self.kv: dict[str, str] = {}
        self.summary = ""
        self.turn_index: int | None = None
        self.tool_call: Segment | None = None
        self.tool_result: Segment | None = None
        # True while still reading structural `Key: value` lines right after
        # a `[Tool Use: ...]` marker; flips false at the first prose body.
        self.header_open = kind == "tool_call"

    @property
    def lines(self) -> int:
        return self.end - self.start + 1

    @property
    def tokens(self) -> int:
        return max(1, self.chars // 4)

    def target(self) -> str:
        for key in PATH_KEYS + COMMAND_KEYS + OTHER_TARGET_KEYS:
            value = self.kv.get(key)
            if value:
                return value
        return "(no target)"


class Turn:
    """A user or assistant turn: one header segment plus its follow-on segments."""

    __slots__ = ("index", "role", "segment", "tool_calls", "results", "envs")

    def __init__(self, index: int, role: str, segment: Segment) -> None:
        self.index = index
        self.role = role
        self.segment = segment
        self.tool_calls: list[Segment] = []
        self.results: list[Segment] = []
        self.envs: list[Segment] = []


def _clean_text(text: str, limit: int = 70) -> str:
    collapsed = " ".join(text.split())
    if len(collapsed) > limit:
        return collapsed[: limit - 1].rstrip() + "…"
    return collapsed


def _is_summary_candidate(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if RE_MARKER_ONLY.match(stripped):
        return False
    if RE_TURN_HEADER.match(stripped):
        return False
    return True


def scan(path: Path) -> tuple[list[Segment], list[Turn], int]:
    """Stream the transcript once and return (segments, turns, line_count)."""
    segments: list[Segment] = []
    turns: list[Turn] = []
    current: Segment | None = None
    in_env = False
    lineno = 0
    current_turn_index: int | None = None

    def begin(kind: str, line_no: int) -> Segment:
        nonlocal current, current_turn_index, in_env
        seg = Segment(kind, line_no)
        seg.id = f"S{len(segments) + 1:03d}"
        seg.turn_index = current_turn_index
        segments.append(seg)
        current = seg
        if kind in ("user", "assistant"):
            turn = Turn(len(turns), kind, seg)
            seg.turn_index = turn.index
            turns.append(turn)
            current_turn_index = turn.index
        if kind == "env":
            in_env = True
        return seg

    def attach(seg: Segment, line: str, line_no: int) -> None:
        seg.end = line_no
        seg.chars += len(line) + 1
        if seg.kind == "tool_call":
            if line_no == seg.start:
                return
            if not line.strip():
                seg.header_open = False
            elif seg.header_open:
                match = RE_KEY_VALUE.match(line)
                if match:
                    key = match.group(1).strip()
                    value = match.group(2).strip()
                    if key in BLOB_KEYS:
                        seg.header_open = False
                    elif (
                        key in PATH_KEYS or key in COMMAND_KEYS or key in OTHER_TARGET_KEYS
                    ):
                        seg.kv.setdefault(key, value.strip("`").strip())
                else:
                    seg.header_open = False
        elif seg.kind == "tool_result":
            if not seg.error:
                if (
                    RE_EXIT_NONZERO.search(line)
                    or line.strip().lower().startswith("command failed")
                ):
                    seg.error = True
            if not seg.summary and _is_summary_candidate(line):
                seg.summary = _clean_text(line)
        elif seg.kind in ("user", "assistant", "preamble"):
            if not seg.summary and _is_summary_candidate(line):
                seg.summary = _clean_text(line)

    with path.open("rb") as handle:
        for line_no, raw in enumerate(handle, 1):
            lineno = line_no
            line = raw.decode("utf-8", errors="replace").rstrip("\r\n")

            if in_env:
                assert current is not None
                attach(current, line, line_no)
                if RE_ENV_END.match(line):
                    in_env = False
                continue

            kind: str | None = None
            name = ""
            error = False
            if RE_USER.match(line):
                kind = "user"
            elif RE_ASSISTANT.match(line):
                kind = "assistant"
            else:
                m_use = RE_TOOL_USE.match(line)
                if m_use:
                    kind = "tool_call"
                    name = m_use.group(1).strip()
                elif RE_TOOL_RESULT.match(line):
                    kind = "tool_result"
                elif RE_TOOL_ERROR.match(line):
                    kind = "tool_result"
                    error = True
                elif RE_ENV_START.match(line):
                    kind = "env"

            if kind is not None:
                seg = begin(kind, line_no)
                if kind == "tool_call":
                    seg.name = name
                if kind == "tool_result":
                    seg.error = error
                attach(seg, line, line_no)
            else:
                if current is None:
                    begin("preamble", line_no)
                assert current is not None
                attach(current, line, line_no)

    if current is None:
        # Empty file: no segments.
        return segments, turns, 0

    # Ensure the last segment ends at the last line if the file had no trailing
    # newline (still counted by enumerate).
    for seg in segments:
        if seg.turn_index is not None:
            turn = turns[seg.turn_index]
            if seg.kind == "tool_call":
                turn.tool_calls.append(seg)
            elif seg.kind == "tool_result":
                turn.results.append(seg)
            elif seg.kind == "env":
                turn.envs.append(seg)

    _pair_results(segments)
    return segments, turns, lineno


def _pair_results(segments: list[Segment]) -> None:
    """Pair each tool_result with the nearest preceding unpaired tool_call."""
    last_call: Segment | None = None
    for seg in segments:
        if seg.kind == "tool_call":
            last_call = seg
        elif seg.kind == "tool_result" and last_call is not None:
            if last_call.tool_result is None:
                last_call.tool_result = seg
                seg.tool_call = last_call
                last_call = None


# ---------------------------------------------------------------------------
# Signal counting
# ---------------------------------------------------------------------------


def _fmt_int(value: int) -> str:
    return f"{value:,}"


def _fmt_range(seg: Segment) -> str:
    if seg.start == seg.end:
        return f"L{seg.start}"
    return f"L{seg.start}-{seg.end}"


def build_index(path: Path, segments: list[Segment], turns: list[Turn], total_lines: int) -> str:
    out: list[str] = []
    total_tokens = sum(seg.tokens for seg in segments)
    tool_calls = [s for s in segments if s.kind == "tool_call"]
    tool_results = [s for s in segments if s.kind == "tool_result"]
    envs = [s for s in segments if s.kind == "env"]
    error_results = [s for s in tool_results if s.error]

    out.append(f"# log-extract index — {path.name}")
    out.append("")
    out.append(
        f"- lines: {_fmt_int(total_lines)} · segments: {len(segments)} · "
        f"tool calls: {len(tool_calls)} · tool results: {len(tool_results)} "
        f"(errors: {len(error_results)}) · env blocks: {len(envs)} · "
        f"~tokens: {_fmt_int(total_tokens)} (chars // 4)"
    )
    out.append(
        f"- turns: {len(turns)} "
        f"(user {sum(1 for t in turns if t.role == 'user')} / "
        f"assistant {sum(1 for t in turns if t.role == 'assistant')})"
    )
    out.append("")

    # --- Struggle signals -------------------------------------------------
    out.append("## Signals")
    out.append("")

    edits: dict[str, list[Segment]] = {}
    reads: dict[str, list[Segment]] = {}
    for seg in tool_calls:
        if seg.name in EDIT_TOOLS:
            target = seg.kv.get("Path") or seg.kv.get("File") or seg.kv.get("Target")
            if target:
                edits.setdefault(target, []).append(seg)
        elif seg.name in READ_TOOLS:
            target = seg.kv.get("Path") or seg.kv.get("File") or seg.kv.get("Target")
            if target:
                reads.setdefault(target, []).append(seg)

    repeated_edits = sorted(
        ((k, v) for k, v in edits.items() if len(v) >= 2),
        key=lambda item: (-len(item[1]), item[0]),
    )
    if repeated_edits:
        out.append("- repeated edits to one file:")
        for target, calls in repeated_edits[:10]:
            ids = ", ".join(c.id for c in calls[:5])
            more = "" if len(calls) <= 5 else f", +{len(calls) - 5} more"
            out.append(f"  - `{target}` — {len(calls)} calls ({ids}{more})")
    else:
        out.append("- repeated edits to one file: none")

    repeated_reads = sorted(
        ((k, v) for k, v in reads.items() if len(v) >= 2),
        key=lambda item: (-len(item[1]), item[0]),
    )
    if repeated_reads:
        out.append("- repeated reads of one file:")
        for target, calls in repeated_reads[:10]:
            ids = ", ".join(c.id for c in calls[:5])
            more = "" if len(calls) <= 5 else f", +{len(calls) - 5} more"
            out.append(f"  - `{target}` — {len(calls)} calls ({ids}{more})")
    else:
        out.append("- repeated reads of one file: none")

    failed_by_target: dict[str, list[Segment]] = {}
    for seg in error_results:
        call = seg.tool_call
        if call is not None:
            key = f"{call.name}({call.target()})"
        else:
            key = "(unpaired result)"
        failed_by_target.setdefault(key, []).append(seg)
    repeated_failures = sorted(
        ((k, v) for k, v in failed_by_target.items() if len(v) >= 2),
        key=lambda item: (-len(item[1]), item[0]),
    )
    if failed_by_target:
        summary_items = ", ".join(
            f"`{k}` — {len(v)}" for k, v in sorted(failed_by_target.items())
        )
        out.append(
            f"- failed tool results: {len(error_results)} total; {summary_items}"
        )
        out.append(
            "- repeated failed commands: "
            + (
                ", ".join(f"`{k}` — {len(v)}" for k, v in repeated_failures[:10])
                if repeated_failures
                else "none"
            )
        )
    else:
        out.append("- failed tool results: none")
        out.append("- repeated failed commands: none")

    if envs:
        env_lines = sum(s.lines for s in envs)
        env_bytes = sum(s.chars for s in envs)
        largest = sorted(envs, key=lambda s: (-s.chars, s.start))[:3]
        largest_text = ", ".join(
            f"{s.id} {_fmt_range(s)} ({s.lines} lines, ~{_fmt_int(s.tokens)} tok)"
            for s in largest
        )
        out.append(
            f"- context dumps: {len(envs)} env blocks · {_fmt_int(env_lines)} lines · "
            f"{env_bytes / 1024:.1f} KB · largest: {largest_text}"
        )
    else:
        out.append("- context dumps: none")

    quiet_turns = [
        t for t in turns if t.role == "assistant" and not t.tool_calls
    ]
    if quiet_turns:
        ids = ", ".join(t.segment.id for t in quiet_turns[:20])
        more = "" if len(quiet_turns) <= 20 else f", +{len(quiet_turns) - 20} more"
        out.append(
            f"- assistant turns with no tool call: {len(quiet_turns)} ({ids}{more})"
        )
    else:
        out.append("- assistant turns with no tool call: none")

    out.append("")

    # --- Chronological outline -------------------------------------------
    out.append("## Outline")
    out.append("")
    out.append(
        "Turn lines carry the turn segment id and range; indented lines are tool "
        "calls with their result reference. Env blocks are listed inline on the "
        "turn that contains them so every segment id is reachable via `--slice`."
    )
    out.append("")

    for turn in turns:
        seg = turn.segment
        parts = [f"- {seg.id} {_fmt_range(seg)} {turn.role.capitalize()}"]
        parts.append(f"{_fmt_int(seg.chars)} chars")
        if turn.tool_calls:
            parts.append(f"tools: {len(turn.tool_calls)}")
        if turn.results:
            parts.append(f"results: {len(turn.results)}")
        if turn.envs:
            env_refs = ", ".join(f"{e.id} {_fmt_range(e)}" for e in turn.envs)
            parts.append(f"env: {env_refs}")
        if seg.summary:
            parts.append(f"“{seg.summary}”")
        out.append(" · ".join(parts))

        for call in turn.tool_calls:
            call_parts = [f"  - {call.id} {_fmt_range(call)} {call.name} → {call.target()}"]
            call_parts.append(f"~{_fmt_int(call.tokens)} tok")
            if call.tool_result is not None:
                res = call.tool_result
                status = "error" if res.error else "ok"
                call_parts.append(f"→ {res.id} {_fmt_range(res)} {status}")
            else:
                call_parts.append("→ result: none")
            out.append(" · ".join(call_parts))

    # Preamble segments (if any) have no turn; list after outline header only.
    preambles = [s for s in segments if s.kind == "preamble"]
    if preambles:
        out.append("")
        out.append("## Preamble")
        out.append("")
        for seg in preambles:
            out.append(f"- {seg.id} {_fmt_range(seg)} · {_fmt_int(seg.chars)} chars")

    return "\n".join(out) + "\n"


def slice_segment(path: Path, segments: list[Segment], segment_id: str) -> bytes:
    match = re.fullmatch(r"[Ss](\d+)", segment_id.strip())
    if not match:
        raise SystemExit(f"bad segment id: {segment_id!r} (expected S001)")
    wanted = f"S{int(match.group(1)):03d}"
    segment = next((s for s in segments if s.id == wanted), None)
    if segment is None:
        raise SystemExit(f"no such segment: {wanted}")

    chunks: list[bytes] = []
    with path.open("rb") as handle:
        for line_no, raw in enumerate(handle, 1):
            if segment.start <= line_no <= segment.end:
                chunks.append(raw)
            if line_no >= segment.end:
                break
    return b"".join(chunks)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="log-extract",
        description="Mechanical stage-1 extraction for raw agent transcripts.",
    )
    parser.add_argument("path", help="path to the raw transcript Markdown file")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--index",
        action="store_true",
        help="print a compact Markdown outline (under ~300 lines for a 23k-line transcript)",
    )
    group.add_argument(
        "--slice",
        metavar="SEGMENT_ID",
        help="print one segment's raw source lines exactly (e.g. S012)",
    )
    args = parser.parse_args(argv)

    path = Path(args.path)
    if not path.is_file():
        raise SystemExit(f"no such file: {path}")

    segments, turns, total_lines = scan(path)

    if args.index:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stdout.write(build_index(path, segments, turns, total_lines))
        return 0

    raw = slice_segment(path, segments, args.slice)
    sys.stdout.buffer.write(raw)
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
