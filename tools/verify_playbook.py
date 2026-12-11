#!/usr/bin/env python3
"""Verify the playbook's publication set, citations, local links, and Refs: traceability.

Refs: P-03, P-10 (STACK.md)
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
STACK_MAP = ROOT / "STACK.md"
LEDGER = ROOT / "research" / "sources.json"
CITATION_RE = re.compile(r"\[\[(\d+)\]\]\((https?://[^)]+)\)")
PLAIN_NUMBER_RE = re.compile(r"(?<!\[)\[(\d+)\](?!\])")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
PRACTICE_DEF_RE = re.compile(r"^\|\s*(P-\d{2})\s*\|", re.MULTILINE)
PRACTICE_HEADING_RE = re.compile(r"^###\s+\d+\..*\((P-\d{2})\)\s*$", re.MULTILINE)
PRACTICE_REFS_RE = re.compile(r"^[ \t]*(?:#|//|\*|<!--)?[ \t]*Refs:[ \t]*((?:P-\d{2}(?:[ \t]*,[ \t]*)?)+)", re.MULTILINE)
REQ_DEF_RE = re.compile(r"^\|\s*(R-\d{3})\s*\|", re.MULTILINE)
REQ_REFS_RE = re.compile(r"^[ \t]*(?:#|//|\*|<!--)?[ \t]*Refs:[ \t]*((?:R-\d{3}(?:[ \t]*,[ \t]*)?)+)", re.MULTILINE)


TRACEABLE_SUFFIXES = {".md", ".py", ".ts", ".yml", ".yaml"}
TRACEABLE_SCRIPTS = {Path("quality-gate/doctor"), Path("quality-gate/install")}


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)


def publication_files() -> set[Path]:
    output = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT,
    ).decode()
    return {
        (ROOT / relative).resolve()
        for relative in output.split("\0")
        if relative and (ROOT / relative).is_file()
    }


def validate_ledger(errors: list[str]) -> dict[int, str]:
    ledger = json.loads(LEDGER.read_text())
    entries = ledger.get("sources", [])
    ids = [int(item["id"]) for item in entries]
    urls = [item["url"] for item in entries]

    expected_ids = list(range(1, len(entries) + 1))
    if ids != expected_ids:
        fail(f"source IDs must be sequential: {ids}", errors)
    if len(urls) != len(set(urls)):
        fail("source ledger contains duplicate URLs", errors)

    return {int(item["id"]): item["url"] for item in entries}


def validate_citations(files: set[Path], sources: dict[int, str], errors: list[str]) -> None:
    readme_seen: set[int] = set()

    for markdown in sorted(path for path in files if path.suffix.lower() == ".md"):
        text = markdown.read_text()
        relative = markdown.relative_to(ROOT)

        for match in CITATION_RE.finditer(text):
            source_id = int(match.group(1))
            url = match.group(2)
            if markdown == README:
                readme_seen.add(source_id)
            expected = sources.get(source_id)
            if expected is None:
                fail(f"{relative} cites unknown source [{source_id}]", errors)
            elif expected != url:
                fail(
                    f"{relative} source [{source_id}] URL differs from ledger: {url} != {expected}",
                    errors,
                )

        for match in PLAIN_NUMBER_RE.finditer(text):
            fail(f"{relative} contains a non-hyperlinked numeric citation [{match.group(1)}]", errors)

    missing = sorted(set(sources) - readme_seen)
    if missing:
        fail(f"README omits ledger sources: {missing}", errors)


def validate_local_links(files: set[Path], errors: list[str]) -> None:
    published_dirs = {
        parent
        for path in files
        for parent in path.parents
        if parent == ROOT or ROOT in parent.parents
    }

    for markdown in sorted(path for path in files if path.suffix.lower() == ".md"):
        text = markdown.read_text()
        relative_path = markdown.relative_to(ROOT)
        for target in MARKDOWN_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0]
            if not relative:
                continue
            destination = (markdown.parent / relative).resolve()
            if destination not in files and destination not in published_dirs:
                fail(f"{relative_path} links outside the publication set: {target}", errors)


def validate_traceability(
    files: set[Path],
    errors: list[str],
    stack_text: str | None = None,
    readme_text: str | None = None,
) -> int:
    """Check that Refs: annotations and stack practice IDs resolve in both directions."""
    stack = STACK_MAP.read_text(encoding="utf-8") if stack_text is None else stack_text
    readme = README.read_text(encoding="utf-8") if readme_text is None else readme_text

    defined = PRACTICE_DEF_RE.findall(stack)
    defined_set = set(defined)
    if len(defined) != len(defined_set):
        fail("STACK.md defines duplicate practice IDs", errors)
    if len(defined_set) != 11:
        fail(f"STACK.md must define the 11 stack practices, found {len(defined_set)}", errors)

    readme_ids = PRACTICE_HEADING_RE.findall(readme)
    if len(readme_ids) != len(defined_set) or set(readme_ids) != defined_set:
        fail("README.md practice headings do not match STACK.md practice IDs", errors)

    inbound: dict[str, list[Path]] = {pid: [] for pid in sorted(defined_set)}
    for path in sorted(files):
        if path == STACK_MAP or (path.suffix.lower() not in TRACEABLE_SUFFIXES and path.relative_to(ROOT) not in TRACEABLE_SCRIPTS):
            continue
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        for match in PRACTICE_REFS_RE.finditer(text):
            for pid in re.findall(r"P-\d{2}", match.group(1)):
                if pid not in defined_set:
                    fail(f"{relative}: Refs: {pid} has no definition in STACK.md", errors)
                else:
                    inbound[pid].append(relative)
        req_ids = set(REQ_DEF_RE.findall(text))
        if req_ids:
            for match in REQ_REFS_RE.finditer(text):
                for rid in re.findall(r"R-\d{3}", match.group(1)):
                    if rid not in req_ids:
                        fail(f"{relative}: Refs: {rid} has no requirement row in that file", errors)

    for pid, claimants in inbound.items():
        if not claimants:
            fail(f"STACK.md: {pid} has no Refs: claim in code, tests, templates, or examples", errors)
    return len(defined_set)


def main() -> int:
    errors: list[str] = []
    files = publication_files()
    sources = validate_ledger(errors)
    validate_citations(files, sources, errors)
    validate_local_links(files, errors)
    practice_count = validate_traceability(files, errors)

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"FAILED: {len(errors)} issue(s)")
        return 1

    print(f"PASS: publication set contains {len(files)} files")
    print("PASS: citations are hyperlinked and match the ledger")
    print("PASS: local Markdown links stay inside the publication set")
    print(f"PASS: {practice_count} stack practice IDs resolve in both directions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
