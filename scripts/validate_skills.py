#!/usr/bin/env python3
"""Validate the structure and required metadata of community skills."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
IGNORED_DIRECTORIES = {".git", ".github", "scripts", "tests"}
REQUIRED_FIELDS = ("name", "description")
FIELD_PATTERN = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$")
SKILL_NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_SKILL_NAME_LENGTH = 64


def skill_directories(root: Path = ROOT) -> list[Path]:
    """Return candidate top-level skill directories in stable order."""
    return sorted(
        path
        for path in root.iterdir()
        if path.is_dir() and path.name not in IGNORED_DIRECTORIES
    )


def frontmatter_fields(
    skill_file: Path, root: Path = ROOT
) -> tuple[dict[str, str], list[str]]:
    """Read simple top-level fields from a skill's YAML frontmatter."""
    lines = skill_file.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        return {}, [f"{skill_file.relative_to(root)}: missing opening frontmatter delimiter"]

    try:
        closing_index = lines.index("---", 1)
    except ValueError:
        return {}, [f"{skill_file.relative_to(root)}: missing closing frontmatter delimiter"]

    fields: dict[str, str] = {}
    for line in lines[1:closing_index]:
        match = FIELD_PATTERN.match(line)
        if match is not None:
            fields[match.group(1)] = match.group(2).strip('"\'')
    return fields, []


def validate(root: Path = ROOT) -> list[str]:
    """Return all validation errors without stopping at the first failure."""
    errors: list[str] = []
    names: dict[str, Path] = {}
    directories = skill_directories(root)
    if not directories:
        return ["No skill directories found"]

    for directory in directories:
        skill_file = directory / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{directory.name}: missing SKILL.md")
            continue

        fields, field_errors = frontmatter_fields(skill_file, root)
        errors.extend(field_errors)
        if field_errors:
            continue

        for field in REQUIRED_FIELDS:
            if not fields.get(field):
                errors.append(f"{skill_file.relative_to(root)}: missing {field}")

        name = fields.get("name")
        if not name:
            continue
        if (
            len(name) > MAX_SKILL_NAME_LENGTH
            or not SKILL_NAME_PATTERN.fullmatch(name)
        ):
            errors.append(f"{skill_file.relative_to(root)}: invalid skill name {name!r}")
        if name != directory.name:
            errors.append(
                f"{skill_file.relative_to(root)}: name {name!r} must match directory {directory.name!r}"
            )
        normalized_name = name.casefold()
        if normalized_name in names:
            first = names[normalized_name].relative_to(root)
            errors.append(
                f"{skill_file.relative_to(root)}: duplicate name also used by {first}"
            )
        else:
            names[normalized_name] = skill_file

    return errors


def main() -> int:
    """Print actionable errors and return a shell-friendly status."""
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_directories())} skill directories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
