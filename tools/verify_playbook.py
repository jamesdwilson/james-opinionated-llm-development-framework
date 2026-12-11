#!/usr/bin/env python3
"""Verify the playbook's publication set, citations, local links, and Refs: traceability.

Refs: P-03, P-10 (STACK.md)
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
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
ID_RE = re.compile(r"\b(?:P-\d{2}|R-\d{3}|J-?\d{2}|Q-\d{3}|AC-\d{3}|V-\d{3})\b")
STACK_ROW_RE = re.compile(
    r'^\|\s*(?:<a id="(p-\d{2})"></a>)?(P-\d{2})\s*\|\s*([^|\n]+?)\s*\|', re.MULTILINE
)
PRACTICE_HEADING_RE = re.compile(r"^###\s+\d+\..*\((P-\d{2})\)\s*$", re.MULTILINE)
TABLE_DEF_RE = re.compile(
    r'^\|\s*(?:<a id="([a-z]+-\d{2,3})"></a>)?((?:R|J|Q|AC|V)-\d{2,3})\s*\|\s*([^|\n]*?)\s*\|',
    re.MULTILINE,
)
HEADING_DEF_RE = re.compile(
    r"^#{2,4}\s+((?:R|J|Q|AC|V)-?\d{2,3})(?::|\s+-\s+)\s*(.+?)\s*$", re.MULTILINE
)
REFS_RE = re.compile(r"^[ \t]*(?:#|//|\*|<!--)?[ \t]*Refs:[ \t]*([^\n]+)", re.MULTILINE)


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


@dataclass(frozen=True)
class Definition:
    id: str
    path: Path
    line: int
    title: str
    anchor: str | None

    @property
    def location(self) -> str:
        anchor = f" (#{self.anchor})" if self.anchor else " (no explicit anchor)"
        return f"{self.path}:{self.line}{anchor}"


@dataclass(frozen=True)
class Reference:
    id: str
    path: Path
    line: int


@dataclass
class TraceabilityIndex:
    definitions: dict[str, list[Definition]] = field(default_factory=dict)
    references: list[Reference] = field(default_factory=list)

    def lookup(self, entity_id: str) -> str:
        defs = self.definitions.get(entity_id, [])
        if not defs:
            return f"{entity_id}: no definition found"
        lines: list[str] = []
        for definition in defs:
            lines.append(f"{entity_id} defined at {definition.location}")
            if definition.title:
                lines.append(f"  {definition.title}")
        refs = [ref for ref in self.references if ref.id == entity_id]
        if refs:
            lines.append("Referenced by:")
            lines.extend(f"  {ref.path}:{ref.line}" for ref in refs)
        else:
            lines.append("Referenced by: none")
        return "\n".join(lines)

    def render_index(self) -> str:
        rows = [("ID", "Defined at", "References")]
        for entity_id in sorted(self.definitions):
            definition = self.definitions[entity_id][0]
            refs = ", ".join(
                f"{ref.path}:{ref.line}" for ref in self.references if ref.id == entity_id
            )
            rows.append((entity_id, definition.location, refs or "-"))
        widths = [max(len(row[col]) for row in rows) for col in range(3)]
        return "\n".join(
            "  ".join(cell.ljust(widths[col]) for col, cell in enumerate(row)).rstrip()
            for row in rows
        )


def is_traceable(relative: Path) -> bool:
    return relative.suffix.lower() in TRACEABLE_SUFFIXES or relative in TRACEABLE_SCRIPTS


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def build_traceability_index(
    files: set[Path],
    stack_text: str | None = None,
    readme_text: str | None = None,
) -> tuple[TraceabilityIndex, list[str]]:
    """Build the repo-wide ID index and collect resolution errors.

    P-XX roles are defined only in STACK.md. Other IDs are defined by non-template
    Markdown table rows or headings. templates/ holds copy-paste placeholders, so it
    is checked for dangling Refs: but never contributes definitions.
    """
    errors: list[str] = []
    index = TraceabilityIndex()
    stack = STACK_MAP.read_text(encoding="utf-8") if stack_text is None else stack_text
    readme = README.read_text(encoding="utf-8") if readme_text is None else readme_text

    for match in STACK_ROW_RE.finditer(stack):
        anchor, pid, title = match.groups()
        if anchor and anchor != pid.lower():
            fail(f"STACK.md:{line_number(stack, match.start())}: anchor #{anchor} does not match {pid}", errors)
        if pid in index.definitions:
            fail(f"STACK.md defines duplicate practice ID {pid}", errors)
        index.definitions.setdefault(pid, []).append(
            Definition(pid, Path("STACK.md"), line_number(stack, match.start()), title, anchor or pid.lower())
        )

    defined_set = set(index.definitions)
    if len(defined_set) != 11:
        fail(f"STACK.md must define the 11 stack practices, found {len(defined_set)}", errors)

    readme_ids = PRACTICE_HEADING_RE.findall(readme)
    if len(readme_ids) != len(defined_set) or set(readme_ids) != defined_set:
        fail("README.md practice headings do not match STACK.md practice IDs", errors)

    for path in sorted(files):
        relative = path.relative_to(ROOT)
        if path == STACK_MAP or not is_traceable(relative):
            continue
        text = path.read_text(encoding="utf-8")
        is_definition_source = relative.suffix.lower() == ".md" and relative.parts[0] != "templates"
        if is_definition_source:
            matches = [(m, m.group(1), m.group(2), m.group(3)) for m in TABLE_DEF_RE.finditer(text)]
            matches += [(m, None, m.group(1), m.group(2)) for m in HEADING_DEF_RE.finditer(text)]
            for match, anchor, entity_id, title in matches:
                line = line_number(text, match.start())
                if anchor and anchor != entity_id.lower():
                    fail(f"{relative}:{line}: anchor #{anchor} does not match {entity_id}", errors)
                if entity_id in index.definitions:
                    prior = index.definitions[entity_id][0]
                    fail(
                        f"{entity_id} defined in more than one place: {prior.path}:{prior.line} and {relative}:{line}",
                        errors,
                    )
                index.definitions.setdefault(entity_id, []).append(
                    Definition(entity_id, relative, line, title.strip(), anchor or entity_id.lower())
                )

        for match in REFS_RE.finditer(text):
            line = line_number(text, match.start())
            for entity_id in ID_RE.findall(match.group(1)):
                index.references.append(Reference(entity_id, relative, line))
                if entity_id not in index.definitions:
                    fail(f"{relative}:{line}: Refs: {entity_id} has no definition in the repository", errors)

    for pid in sorted(defined_set):
        if not any(ref.id == pid for ref in index.references):
            fail(f"STACK.md: {pid} has no Refs: claim in code, tests, templates, or examples", errors)
    return index, errors


def validate_traceability(
    files: set[Path],
    errors: list[str],
    stack_text: str | None = None,
    readme_text: str | None = None,
) -> int:
    """Check that Refs: annotations and stack practice IDs resolve in both directions."""
    index, index_errors = build_traceability_index(files, stack_text=stack_text, readme_text=readme_text)
    errors.extend(index_errors)
    return sum(1 for entity_id in index.definitions if entity_id.startswith("P-"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify playbook citations, links, and Refs: traceability.")
    parser.add_argument("--index", action="store_true", help="print every defined ID, its location, and inbound Refs:")
    parser.add_argument("--lookup", metavar="ID", help="print where ID is defined and every Refs: line citing it")
    args = parser.parse_args(argv)

    errors: list[str] = []
    files = publication_files()
    sources = validate_ledger(errors)
    validate_citations(files, sources, errors)
    validate_local_links(files, errors)
    index, traceability_errors = build_traceability_index(files)
    errors.extend(traceability_errors)
    practice_count = sum(1 for entity_id in index.definitions if entity_id.startswith("P-"))

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"FAILED: {len(errors)} issue(s)")
        return 1

    if args.lookup:
        entity_id = args.lookup.upper()
        if entity_id not in index.definitions:
            print(f"ERROR: {entity_id} has no definition in the repository")
            return 1
        print(index.lookup(entity_id))
        return 0

    if args.index:
        print(index.render_index())
        return 0

    print(f"PASS: publication set contains {len(files)} files")
    print("PASS: citations are hyperlinked and match the ledger")
    print("PASS: local Markdown links stay inside the publication set")
    print(f"PASS: {practice_count} stack practice IDs and all Refs: annotations resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
