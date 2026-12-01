#!/usr/bin/env python3
"""Validate tldr-3/SKILL.md frontmatter, structure, and local references."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "tldr-3"
SKILL = SKILL_DIR / "SKILL.md"
EXPECTED_NAME = "tldr-3"
DESCRIPTION_LIMIT = 1024
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
REQUIRED_SECTIONS = (
    "## Core Rules",
    "## Long-Context Pre-Processing (Map-Reduce)",
    "### Mode 1:",
    "### Mode 2:",
    "### Mode 3:",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        fail("SKILL.md must start with YAML frontmatter (---)")
    if text.startswith("---\r\n"):
        remainder = text[5:]
    elif text.startswith("---\n"):
        remainder = text[4:]
    else:
        fail("SKILL.md must start with YAML frontmatter (---) on its own line")

    # Accept either \n--- or \r\n--- as the closing marker.
    match = re.search(r"\r?\n---(?:\r?\n|$)", remainder)
    if not match:
        fail("SKILL.md frontmatter is not closed")

    raw = remainder[: match.start()]
    body = remainder[match.end() :]
    fields: dict[str, str] = {}
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in line:
            fail(f"unexpected frontmatter line: {line}")
        key, value = line.split(":", 1)
        key = key.strip()
        if not key or key in fields:
            fail(f"invalid or duplicate frontmatter key: {key!r}")
        fields[key] = value.strip().strip("\"'")
    return fields, body


def check_local_links(body: str) -> int:
    skill_root = SKILL_DIR.resolve()
    checked = 0
    for raw_target in LINK_RE.findall(body):
        target = raw_target.strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (SKILL.parent / target).resolve()
        try:
            resolved.relative_to(skill_root)
        except ValueError:
            fail(f"local link escapes tldr-3/ skill directory: {raw_target!r}")
        if not resolved.is_file():
            fail(f"referenced local file is missing: {raw_target!r}")
        if not resolved.read_text(encoding="utf-8").strip():
            fail(f"referenced local file is empty: {raw_target!r}")
        checked += 1
    return checked


def main() -> None:
    if not SKILL.is_file():
        fail("tldr-3/SKILL.md is missing")

    text = SKILL.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)

    name = fields.get("name")
    if name != EXPECTED_NAME:
        fail(f"name must be {EXPECTED_NAME!r}, got {name!r}")
    if not NAME_RE.fullmatch(name):
        fail("name must be lowercase letters, numbers, and hyphens")

    description = fields.get("description", "")
    if not description:
        fail("description is missing or empty")
    if len(description) > DESCRIPTION_LIMIT:
        fail(
            f"description is {len(description)} characters "
            f"(limit {DESCRIPTION_LIMIT})"
        )

    if "name" not in fields or "description" not in fields:
        fail("frontmatter must include name and description")

    if not body.strip():
        fail("SKILL.md has no body after frontmatter")

    for section in REQUIRED_SECTIONS:
        if section not in body:
            fail(f"SKILL.md is missing required section marker: {section!r}")

    checked_links = check_local_links(body)
    if checked_links == 0:
        fail("SKILL.md must link to at least one local reference file inside tldr-3/")

    print(
        f"PASS: tldr-3/SKILL.md frontmatter, sections, and {checked_links} local reference(s) are valid"
    )


if __name__ == "__main__":
    main()
