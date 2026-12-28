#!/usr/bin/env python3
"""budget-check — approximate instruction-budget checker for steering artifacts.

Standard library only. Measures, reports, and exits with a verdict; never
rewrites files.

Usage:
    uv run budget-check <path> [options]
    python -m agent_reflection_lab.budget_check <path> [options]

    <path>            a SKILL.md, a mode Markdown file, or a directory of them
                      (every *.md under the directory, recursively).

Options:
    --ceiling N       instruction ceiling (default 150)
    --baseline N      harness overhead floor (default 0; pass 50 to include
                      the approximate Claude Code baseline from
                      logs/instructions.md)
    --agents PATH     project-level AGENTS.md / CLAUDE.md whose instructions
                      are added to the overhead
    --verbose         list every line counted as an instruction

Heuristics (deliberately approximate and documented so nobody mistakes them
for a tokenizer or a linter):

- Token cost: characters // 4. An estimate, not a tokenizer.
- Instruction-like unit: one of
    * a numbered list item (``1. ...`` / ``1) ...``),
    * a bullet item containing a modal verb (must, should, shall, always,
      never, do not, don't, need to, required, prefer, ensure) or starting
      with an imperative verb,
    * one sentence in the YAML front-matter ``description`` field.
- Lines inside fenced code blocks are ignored.
- Overhead: --baseline plus the instruction count of --agents, if given.
- Total = instructions + overhead.
- Verdict: ``over`` when total > ceiling, ``near`` when headroom <= 20% of
  the ceiling, otherwise ``ok``.
- Exit code: 0 when every file is ok or near; 1 when any file is over; 2 on
  usage errors.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RE_NUMBERED = re.compile(r"^\s*\d+[.)]\s+(.*)$")
RE_BULLET = re.compile(r"^\s*[-*+]\s+(.*)$")
RE_FENCE = re.compile(r"^\s*(```|~~~)")
RE_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")

MODAL_RE = re.compile(
    r"\b(must|should|shall|always|never|do not|don't|need to|required|prefer|ensure)\b",
    re.IGNORECASE,
)

# A small set of common imperative verbs used to recognise a bullet that
# states a rule without a modal. Heuristic, not a parser.
IMPERATIVE_VERBS = {
    "add", "apply", "avoid", "call", "check", "cite", "close", "compress",
    "count", "create", "delete", "do", "don't", "ensure", "flag", "follow",
    "give", "include", "keep", "link", "list", "make", "measure", "name",
    "never", "open", "pass", "point", "prefer", "put", "read", "record",
    "remove", "report", "require", "return", "run", "ship", "show", "split",
    "start", "state", "stop", "treat", "use", "verify", "write",
}


class CountedLine:
    def __init__(self, lineno: int, text: str, kind: str):
        self.lineno = lineno
        self.text = text
        self.kind = kind
        self.tokens = max(1, len(text) // 4)


def read_front_matter(text: str) -> tuple[dict, int]:
    """Return (front_matter, body_start_index) for a leading ``---`` block."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, 0
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            data: dict[str, str] = {}
            key = None
            buf: list[str] = []
            for raw in lines[1:idx]:
                match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw)
                if match:
                    if key is not None:
                        data[key] = " ".join(buf).strip()
                    key, value = match.group(1), match.group(2).strip()
                    buf = [value] if value else []
                elif key is not None:
                    buf.append(raw.strip())
            if key is not None:
                data[key] = " ".join(buf).strip()
            return data, idx + 1
    return {}, 0


def count_file(path: Path) -> tuple[list[CountedLine], int]:
    """Return (instruction lines, approximate tokens) for one Markdown file."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    front, body_start = read_front_matter(text)
    counted: list[CountedLine] = []

    description = front.get("description", "")
    if description:
        for sentence in (s.strip() for s in RE_SENTENCE_SPLIT.split(description)):
            if sentence:
                kind = "front-matter description"
                counted.append(CountedLine(1, sentence, kind))

    in_fence = False
    for idx in range(body_start, len(lines)):
        raw = lines[idx]
        if RE_FENCE.match(raw):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        numbered = RE_NUMBERED.match(raw)
        if numbered:
            counted.append(CountedLine(idx + 1, raw.strip(), "numbered"))
            continue
        bullet = RE_BULLET.match(raw)
        if bullet:
            content = bullet.group(1).strip()
            first = re.split(r"[\s`*_]+", content, maxsplit=1)[0].lower()
            if MODAL_RE.search(content) or first in IMPERATIVE_VERBS:
                counted.append(CountedLine(idx + 1, raw.strip(), "bullet"))

    tokens = len(text) // 4
    return counted, tokens


def count_agents(path: Path) -> int:
    counted, _ = count_file(path)
    return len(counted)


def verdict_for(total: int, ceiling: int) -> str:
    if total > ceiling:
        return "over"
    headroom = ceiling - total
    if headroom <= ceiling * 0.2:
        return "near"
    return "ok"


def collect_files(target: Path) -> list[Path]:
    if target.is_dir():
        return sorted(p for p in target.rglob("*.md") if p.is_file())
    return [target]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="budget-check",
        description="Approximate instruction-budget checker for steering artifacts.",
    )
    parser.add_argument("path", help="SKILL.md, mode file, or a directory of them")
    parser.add_argument("--ceiling", type=int, default=150, help="instruction ceiling (default 150)")
    parser.add_argument(
        "--baseline",
        type=int,
        default=0,
        help="harness overhead floor (default 0)",
    )
    parser.add_argument(
        "--agents",
        default=None,
        help="optional AGENTS.md / CLAUDE.md path added to the overhead",
    )
    parser.add_argument("--verbose", action="store_true", help="list every counted line")
    args = parser.parse_args(argv)

    target = Path(args.path)
    if not target.exists():
        print(f"budget-check: path not found: {target}", file=sys.stderr)
        return 2

    overhead = args.baseline
    if args.agents:
        agents_path = Path(args.agents)
        if not agents_path.exists():
            print(f"budget-check: agents file not found: {agents_path}", file=sys.stderr)
            return 2
        overhead += count_agents(agents_path)

    files = collect_files(target)
    if not files:
        print(f"budget-check: no Markdown files under {target}", file=sys.stderr)
        return 2

    any_over = False
    print(f"ceiling {args.ceiling} | harness baseline {args.baseline}"
          + (f" | agents {args.agents}" if args.agents else "")
          + f" | total overhead {overhead}")
    print()
    print("| file | instructions | overhead | total | headroom | ceiling | verdict | tokens~ |")
    print("|---|---|---|---|---|---|---|---|")
    rows = []
    for path in files:
        counted, tokens = count_file(path)
        instructions = len(counted)
        total = instructions + overhead
        headroom = args.ceiling - total
        verdict = verdict_for(total, args.ceiling)
        if verdict == "over":
            any_over = True
        rows.append((path, counted, instructions, total, headroom, verdict, tokens))
        print(
            f"| {path} | {instructions} | {overhead} | {total} | {headroom} "
            f"| {args.ceiling} | {verdict} | {tokens} |"
        )

    for path, counted, _instructions, total, headroom, verdict, _tokens in rows:
        print()
        print(f"## {path} — {verdict} (total {total}, headroom {headroom})")
        top = sorted(counted, key=lambda c: c.tokens, reverse=True)[:5]
        if top:
            print("Top contributing lines:")
            for item in top:
                preview = item.text if len(item.text) <= 100 else item.text[:97] + "..."
                print(f"  - L{item.lineno} [{item.kind}] ~{item.tokens} tok: {preview}")
        if args.verbose:
            print("All counted lines:")
            for item in counted:
                print(f"  - L{item.lineno} [{item.kind}] ~{item.tokens} tok: {item.text}")

    return 1 if any_over else 0


if __name__ == "__main__":
    sys.exit(main())
