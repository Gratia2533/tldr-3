#!/usr/bin/env python3
"""Validate tldr-3/SKILL.md has the required Agent Skill frontmatter."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "tldr-3" / "SKILL.md"
EXPECTED_NAME = "tldr-3"
DESCRIPTION_LIMIT = 1024
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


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

    print("PASS: tldr-3/SKILL.md frontmatter and body are valid")


if __name__ == "__main__":
    main()
