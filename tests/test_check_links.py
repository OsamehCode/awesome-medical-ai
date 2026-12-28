"""Offline tests for tools/check_links.py (no network access)."""

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_links", ROOT / "tools" / "check_links.py")
check_links = importlib.util.module_from_spec(_spec)
sys.modules["check_links"] = check_links
_spec.loader.exec_module(check_links)

CLEAN = """# Demo

## Contents

- [Datasets](#datasets)

## Datasets

- [Alpha Dataset](https://example.org/alpha) — First dataset.
- [Beta Dataset](https://example.org/beta) — Second dataset.

## Tools

- [Gamma Tool](https://github.com/example/gamma) — A tool.
"""


def test_clean_file_passes():
    report = check_links.check_offline(CLEAN)
    assert report.ok, report.problems
    assert len(report.entries) == 3


def test_duplicate_url_detected():
    text = CLEAN.replace(
        "https://example.org/beta", "https://example.org/alpha/"
    )
    report = check_links.check_offline(text)
    assert not report.ok
    assert any("duplicate" in p for p in report.problems)


def test_bad_format_flagged():
    text = CLEAN.replace(
        "- [Beta Dataset](https://example.org/beta) — Second dataset.",
        "- Beta Dataset https://example.org/beta second dataset",
    )
    report = check_links.check_offline(text)
    assert not report.ok
    assert any("malformed" in p for p in report.problems)


def test_missing_description_flagged():
    text = CLEAN.replace(" — Second dataset.", "")
    report = check_links.check_offline(text)
    assert not report.ok
    assert any("malformed" in p for p in report.problems)


def test_invalid_url_flagged():
    text = CLEAN.replace("https://example.org/alpha", "notaurl")
    report = check_links.check_offline(text)
    assert not report.ok
    assert any("invalid URL" in p for p in report.problems)


def test_unsorted_entries_flagged():
    text = CLEAN.replace(
        "- [Alpha Dataset](https://example.org/alpha) — First dataset.\n"
        "- [Beta Dataset](https://example.org/beta) — Second dataset.",
        "- [Beta Dataset](https://example.org/beta) — Second dataset.\n"
        "- [Alpha Dataset](https://example.org/alpha) — First dataset.",
    )
    report = check_links.check_offline(text)
    assert not report.ok
    assert any("alphabetical" in p for p in report.problems)


def test_contents_section_not_linted():
    # TOC anchor links have no description but must not be flagged.
    report = check_links.check_offline(CLEAN)
    assert report.ok


def test_real_readme_passes():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    report = check_links.check_offline(text)
    assert report.ok, report.problems
    assert len(report.entries) >= 60
