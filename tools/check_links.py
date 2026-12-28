#!/usr/bin/env python3
"""Offline link/format checker for the awesome-medical-ai README.

Stdlib only. By default it performs offline checks only:

* every list entry in a category section matches
  ``- [Name](https://...) — one-line description.``
* entry URLs are well-formed http(s) URLs with a host
* no duplicate entry URLs (trailing slash / case-insensitive host)
* entries are sorted alphabetically (case-insensitive) within a section

With ``--online`` it additionally issues HTTP HEAD requests (urllib) for
each entry URL and reports non-2xx/3xx responses. Online mode is never
used in CI or tests.

Usage:
    python tools/check_links.py [README.md] [--online] [--timeout 10]
Exit code 0 = clean, 1 = problems found, 2 = usage/IO error.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse

# Sections that are not resource categories; their list items are not linted.
SKIP_SECTIONS = {"contents", "contributing", "author", "license"}

ENTRY_RE = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\) — (?P<desc>.+)$")
HEADING_RE = re.compile(r"^##\s+(?P<title>.+?)\s*$")


@dataclass
class Entry:
    section: str
    name: str
    url: str
    description: str
    line_no: int


@dataclass
class Report:
    entries: list[Entry] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.problems


def _normalize_url(url: str) -> str:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    path = parsed.path.rstrip("/")
    return f"{parsed.scheme.lower()}://{host}{path}" + (
        f"?{parsed.query}" if parsed.query else ""
    )


def parse_entries(text: str) -> tuple[list[Entry], list[str]]:
    """Parse category entries; return (entries, format problems)."""
    entries: list[Entry] = []
    problems: list[str] = []
    section: str | None = None
    for line_no, line in enumerate(text.splitlines(), start=1):
        heading = HEADING_RE.match(line)
        if heading:
            section = heading.group("title").strip()
            continue
        if section is None or section.lower() in SKIP_SECTIONS:
            continue
        if not line.startswith("- "):
            continue
        match = ENTRY_RE.match(line)
        if not match:
            problems.append(
                f"line {line_no}: malformed entry (expected "
                f"'- [Name](url) — description'): {line.strip()!r}"
            )
            continue
        entries.append(
            Entry(
                section=section,
                name=match.group("name").strip(),
                url=match.group("url").strip(),
                description=match.group("desc").strip(),
                line_no=line_no,
            )
        )
    return entries, problems


def check_offline(text: str) -> Report:
    report = Report()
    entries, problems = parse_entries(text)
    report.entries = entries
    report.problems.extend(problems)

    seen: dict[str, Entry] = {}
    for entry in entries:
        parsed = urlparse(entry.url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            report.problems.append(
                f"line {entry.line_no}: invalid URL {entry.url!r} for {entry.name!r}"
            )
        if not entry.description:
            report.problems.append(
                f"line {entry.line_no}: empty description for {entry.name!r}"
            )
        key = _normalize_url(entry.url)
        if key in seen:
            first = seen[key]
            report.problems.append(
                f"line {entry.line_no}: duplicate URL {entry.url!r} "
                f"(first seen line {first.line_no} as {first.name!r})"
            )
        else:
            seen[key] = entry

    # Alphabetical order within each section.
    by_section: dict[str, list[Entry]] = {}
    for entry in entries:
        by_section.setdefault(entry.section, []).append(entry)
    for section, items in by_section.items():
        for prev, cur in zip(items, items[1:]):
            if cur.name.casefold() < prev.name.casefold():
                report.problems.append(
                    f"line {cur.line_no}: {cur.name!r} is out of alphabetical "
                    f"order in section {section!r} (after {prev.name!r})"
                )
    return report


def check_online(entries: list[Entry], timeout: float = 10.0) -> list[str]:
    """HEAD-request each entry URL. Not used in CI/tests."""
    import urllib.error
    import urllib.request

    problems: list[str] = []
    for entry in entries:
        request = urllib.request.Request(
            entry.url, method="HEAD", headers={"User-Agent": "awesome-medical-ai-link-checker"}
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                if response.status >= 400:
                    problems.append(
                        f"line {entry.line_no}: {entry.url} returned HTTP {response.status}"
                    )
        except urllib.error.HTTPError as exc:
            # Some hosts reject HEAD; treat 405/403 as reachable-but-unverifiable.
            if exc.code not in {403, 405}:
                problems.append(
                    f"line {entry.line_no}: {entry.url} returned HTTP {exc.code}"
                )
        except Exception as exc:  # network errors, DNS, TLS, timeouts
            problems.append(f"line {entry.line_no}: {entry.url} failed: {exc}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default="README.md", help="Markdown file to check")
    parser.add_argument("--online", action="store_true", help="Also HEAD-request every entry URL")
    parser.add_argument("--timeout", type=float, default=10.0, help="Online timeout in seconds")
    args = parser.parse_args(argv)

    path = Path(args.path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot read {path}: {exc}", file=sys.stderr)
        return 2

    report = check_offline(text)
    if args.online:
        report.problems.extend(check_online(report.entries, timeout=args.timeout))

    sections: dict[str, int] = {}
    for entry in report.entries:
        sections[entry.section] = sections.get(entry.section, 0) + 1
    for section, count in sections.items():
        print(f"{section}: {count}")
    print(f"total entries: {len(report.entries)}")

    if report.problems:
        print(f"\n{len(report.problems)} problem(s):", file=sys.stderr)
        for problem in report.problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
