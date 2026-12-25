import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_docs import validate_repository


class DocumentationValidatorTests(unittest.TestCase):
    def make_repository(self, root: Path) -> None:
        for relative in (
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
        ):
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# Fixture\n", encoding="utf-8")

    def test_valid_local_and_external_links_pass(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / "docs/01-discovery/target.md").write_text("# Target\n", encoding="utf-8")
            (root / "README.md").write_text(
                "[local](docs/01-discovery/target.md) [external](https://example.com) [anchor](#top)\n",
                encoding="utf-8",
            )
            self.assertEqual(validate_repository(root), [])

    def test_broken_local_link_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / "README.md").write_text("[missing](docs/missing.md)\n", encoding="utf-8")
            errors = validate_repository(root)
            self.assertTrue(any("Broken local link" in error for error in errors))

    def test_missing_required_file_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_repository(root)
            (root / "AGENTS.md").unlink()
            errors = validate_repository(root)
            self.assertTrue(any("Required file is missing: AGENTS.md" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
