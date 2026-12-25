#!/usr/bin/env python3
"""Validate repository Markdown encoding, required governance files, and local links."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

REQUIRED_FILES = (
    "README.md",
    "AGENTS.md",
    "docs/00-governance/project-charter.md",
    "docs/00-governance/project-context.md",
    "docs/00-governance/project-status.md",
    "docs/00-governance/ai-agent-handoff.md",
    "docs/00-governance/ai-change-protocol.md",
    "docs/00-governance/event-log.md",
    "docs/00-governance/decision-log.md",
    "docs/00-governance/risk-register.md",
    "docs/00-governance/change-control.md",
    "docs/01-discovery/discovery-plan.md",
    "docs/01-discovery/open-questions.md",
)

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))")


def validate_repository(root: Path) -> list[str]:
    errors: list[str] = []

    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f"Required file is missing: {relative}")

    markdown_files = sorted(root.rglob("*.md"))
    for markdown_file in markdown_files:
        if any(part in {".git", "node_modules"} for part in markdown_file.parts):
            continue

        relative_source = markdown_file.relative_to(root).as_posix()
        try:
            content = markdown_file.read_text(encoding="utf-8")
        except UnicodeDecodeError as error:
            errors.append(f"Invalid UTF-8 in {relative_source}: {error}")
            continue

        for match in LINK_PATTERN.finditer(content):
            raw_target = match.group(1) or match.group(2) or ""
            target = raw_target.strip()
            if not target or target.startswith("#"):
                continue

            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue

            path_text = unquote(parsed.path)
            if not path_text:
                continue

            candidate = root / path_text.lstrip("/") if path_text.startswith("/") else markdown_file.parent / path_text
            if not candidate.exists():
                errors.append(f"Broken local link in {relative_source}: {target}")

    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = validate_repository(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Documentation validation failed with {len(errors)} issue(s).", file=sys.stderr)
        return 1

    print(f"Documentation validation passed for {root}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
