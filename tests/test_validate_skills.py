"""Regression tests for the skill validator."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


VALIDATOR_PATH = (
    Path(__file__).resolve().parents[1] / "scripts" / "validate_skills.py"
)
SPEC = importlib.util.spec_from_file_location("validate_skills", VALIDATOR_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load skill validator")
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class ValidateSkillsTest(unittest.TestCase):
    """Exercise repository-level skill naming rules."""

    def validate_skill(self, directory: str, name: str) -> list[str]:
        """Create one temporary skill and return validation errors."""
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            skill_directory = root / directory
            skill_directory.mkdir()
            (skill_directory / "SKILL.md").write_text(
                f'---\nname: {name}\ndescription: "Test skill"\n---\n',
                encoding="utf-8",
            )
            return VALIDATOR.validate(root)

    def test_accepts_matching_valid_name(self) -> None:
        self.assertEqual(self.validate_skill("example-skill", "example-skill"), [])

    def test_rejects_name_that_differs_from_directory(self) -> None:
        self.assertIn(
            "name 'other-skill' must match directory 'example-skill'",
            self.validate_skill("example-skill", "other-skill")[0],
        )

    def test_rejects_invalid_skill_name(self) -> None:
        self.assertIn(
            "invalid skill name 'Example_Skill'",
            self.validate_skill("Example_Skill", "Example_Skill")[0],
        )


if __name__ == "__main__":
    unittest.main()
