#!/usr/bin/env python3
"""issues-index — regenerate issues/README.md from ticket front-matter.

Standard library only. Reads every ``issues/tickets/*.md`` front-matter block
plus the map file and rewrites ``issues/README.md``. The output is
deterministic: regenerating with no ticket change produces identical bytes.

Usage:
    uv run issues-index
    uv run issues-index --issues-dir issues
    python -m agent_reflection_lab.issues_index

Sections (per ticket 013 and 033):
- Frontier — open tickets with every ``blocked_by`` id closed, sorted by id;
  title, type, whether claimed, and the one-line question.
- Blocked — open tickets with unmet ``blocked_by``, naming what each waits on
  by ticket title rather than id.
- Closed — one line per closed ticket: title, the one-line gist of its
  ``## Resolution``, and a link.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

RE_KEY_VALUE = re.compile(r"^([A-Za-z_][\w-]*):\s*(.*)$")
RE_HEADING2 = re.compile(r"^##\s+(.+?)\s*$")
RE_LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
RE_SPACE = re.compile(r"\s+")
RE_LIST_PREFIX = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")

COMMAND = "uv run issues-index"
GIST_LIMIT = 160


@dataclass
class Ticket:
    id: str
    title: str
    status: str
    type: str
    blocked_by: list[str]
    assignee: str | None
    filename: str
    question: str
    gist: str

    @property
    def link(self) -> str:
        return f"tickets/{self.filename}"


def parse_scalar(raw: str) -> object:
    raw = raw.strip()
    if raw == "" or raw.lower() == "null":
        return None
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        return [part.strip().strip("'\"") for part in inner.split(",") if part.strip()]
    return raw.strip("'\"")


def parse_front_matter(text: str) -> tuple[dict[str, object], list[str]]:
    """Return (front_matter, body_lines) for a leading ``---`` block."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, lines
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            data: dict[str, object] = {}
            for raw in lines[1:idx]:
                match = RE_KEY_VALUE.match(raw)
                if match:
                    data[match.group(1)] = parse_scalar(match.group(2))
            return data, lines[idx + 1 :]
    return {}, lines


def extract_section(body_lines: list[str], title: str) -> list[str]:
    """Return a level-2 section's lines with fenced code blocks removed."""
    start: int | None = None
    for idx, line in enumerate(body_lines):
        match = RE_HEADING2.match(line)
        if match and match.group(1).strip().lower() == title.lower():
            start = idx + 1
            break
    if start is None:
        return []
    kept: list[str] = []
    in_fence = False
    for line in body_lines[start:]:
        if line.startswith("## "):
            break
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            kept.append(line)
    return kept


def clean_inline(text: str) -> str:
    text = RE_LINK.sub(r"\1", text)
    text = text.replace("**", "")
    return RE_SPACE.sub(" ", text).strip()


def first_meaningful_line(lines: list[str]) -> str:
    for line in lines:
        if line.strip():
            return RE_LIST_PREFIX.sub("", line).strip()
    return ""


def one_line(text: str, limit: int | None = None) -> str:
    text = clean_inline(text)
    text = text.rstrip(":").strip()
    if limit is not None and len(text) > limit:
        cut = text.rfind(" ", 0, limit)
        if cut == -1:
            cut = limit
        text = text[:cut].rstrip(" ,;:.") + "…"
    return text


def first_sentence(text: str) -> str:
    cleaned = clean_inline(text)
    match = re.match(r"(.+?[.!?])(?:\s|$)", cleaned)
    if match:
        cleaned = match.group(1)
    return cleaned.rstrip(":").strip()


def read_ticket(path: Path) -> Ticket:
    front, body = parse_front_matter(path.read_text(encoding="utf-8"))
    question = first_sentence(first_meaningful_line(extract_section(body, "Question")))
    gist = one_line(first_meaningful_line(extract_section(body, "Resolution")), GIST_LIMIT)
    if not gist:
        gist = "no resolution recorded"
    blocked_raw = front.get("blocked_by")
    blocked_by = [str(item) for item in blocked_raw] if isinstance(blocked_raw, list) else []
    assignee_raw = front.get("assignee")
    assignee = str(assignee_raw) if assignee_raw else None
    return Ticket(
        id=str(front.get("id", path.stem.split("-", 1)[0])),
        title=str(front.get("title", path.stem)),
        status=str(front.get("status", "open")).lower(),
        type=str(front.get("type", "")),
        blocked_by=blocked_by,
        assignee=assignee,
        filename=path.name,
        question=question,
        gist=gist,
    )


def read_map(issues_dir: Path) -> tuple[str, str]:
    map_path = issues_dir / "wayfinder-map.md"
    if not map_path.is_file():
        return "Tracker", ""
    front, body = parse_front_matter(map_path.read_text(encoding="utf-8"))
    title = str(front.get("title", "Tracker"))
    destination_lines = [line.strip() for line in extract_section(body, "Destination") if line.strip()]
    paragraph = destination_lines[0] if destination_lines else ""
    destination = clean_inline(paragraph)
    match = re.match(r"(.+?[.!?])(?:\s|$)", destination)
    if match:
        destination = match.group(1)
    destination = destination.rstrip(". ")
    if destination:
        destination = destination[0].lower() + destination[1:]
    return title, destination


def escape_cell(text: str) -> str:
    return text.replace("|", "\\|")


def render(tickets: list[Ticket], map_title: str, destination: str) -> str:
    by_id = {ticket.id: ticket for ticket in tickets}
    open_tickets = sorted((t for t in tickets if t.status == "open"), key=lambda t: t.id)
    closed_tickets = sorted((t for t in tickets if t.status == "closed"), key=lambda t: t.id)

    def unmet(ticket: Ticket) -> list[str]:
        return [
            bid for bid in ticket.blocked_by
            if bid not in by_id or by_id[bid].status != "closed"
        ]

    frontier = [t for t in open_tickets if not unmet(t)]
    blocked = [t for t in open_tickets if unmet(t)]

    lines: list[str] = [
        "<!-- generated: regenerate after any ticket status change -->",
        "",
        "# Tracker index",
        "",
    ]
    header = f"Map: [{map_title}](wayfinder-map.md)."
    if destination:
        header += f" Destination: {destination}."
    lines.append(header)
    lines.append("")
    lines.append(
        f"Generated file. Do not edit by hand; regenerate from ticket front-matter with `{COMMAND}`."
    )
    lines.append("")
    lines.append("## Frontier — open, unblocked")
    lines.append("")
    lines.append("| id | ticket | type | claimed | question |")
    lines.append("|---|---|---|---|---|")
    if frontier:
        for ticket in frontier:
            claimed = ticket.assignee or "unclaimed"
            lines.append(
                f"| {ticket.id} | [{escape_cell(ticket.title)}]({ticket.link}) | "
                f"{ticket.type} | {escape_cell(claimed)} | {escape_cell(ticket.question)} |"
            )
    else:
        lines.append("| — | _none_ | — | — | — |")
    lines.append("")
    lines.append("## Blocked — open, waiting")
    lines.append("")
    lines.append("| id | ticket | waits on |")
    lines.append("|---|---|---|")
    if blocked:
        for ticket in blocked:
            waits = "; ".join(by_id[bid].title if bid in by_id else bid for bid in unmet(ticket))
            lines.append(
                f"| {ticket.id} | [{escape_cell(ticket.title)}]({ticket.link}) | "
                f"{escape_cell(waits)} |"
            )
    else:
        lines.append("| — | _none_ | — |")
    lines.append("")
    lines.append("## Closed — decisions so far")
    lines.append("")
    if closed_tickets:
        for ticket in closed_tickets:
            lines.append(f"- [{ticket.title}]({ticket.link}): {ticket.gist}")
    else:
        lines.append("_No closed tickets._")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="issues-index",
        description="Regenerate issues/README.md from ticket front-matter.",
    )
    parser.add_argument(
        "--issues-dir",
        default="issues",
        help="Path to the tracker directory containing tickets/ and wayfinder-map.md (default: issues).",
    )
    args = parser.parse_args(argv)

    issues_dir = Path(args.issues_dir)
    tickets_dir = issues_dir / "tickets"
    if not tickets_dir.is_dir():
        print(f"issues-index: ticket directory not found: {tickets_dir}", file=sys.stderr)
        return 2

    tickets = [read_ticket(path) for path in sorted(tickets_dir.glob("*.md"))]
    if not tickets:
        print(f"issues-index: no tickets found in {tickets_dir}", file=sys.stderr)
        return 2

    map_title, destination = read_map(issues_dir)
    content = render(tickets, map_title, destination)
    output_path = issues_dir / "README.md"
    output_path.write_text(content, encoding="utf-8", newline="\n")
    open_count = sum(1 for ticket in tickets if ticket.status == "open")
    closed_count = len(tickets) - open_count
    print(
        f"Wrote {output_path}: {len(tickets)} tickets "
        f"({open_count} open, {closed_count} closed)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
