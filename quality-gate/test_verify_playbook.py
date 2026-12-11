"""Bidirectional prose-to-code traceability checks for verify_playbook.py.

Refs: P-03, P-10 (STACK.md)
Run: python3 -m unittest discover -s quality-gate -p 'test_*.py'
"""
import importlib.util
from pathlib import Path
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("verify_playbook", ROOT / "tools" / "verify_playbook.py")
verify = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verify)

STACK_TEXT = "\n".join(f"| P-{i:02d} | Role {i} | Purpose | Check | Boundary | Source |" for i in range(1, 12))
README_TEXT = "\n".join(f"### {i}. Role {i} (P-{i:02d})" for i in range(1, 12))


class VerifyPlaybookTraceabilityTests(unittest.TestCase):
    def run_check(self, files: dict[Path, str], stack: str = STACK_TEXT, readme: str = README_TEXT):
        errors: list[str] = []

        def fake_read_text(self: Path, *args, **kwargs) -> str:
            if self == verify.ROOT / "STACK.md":
                return stack
            if self == verify.ROOT / "README.md":
                return readme
            return files[self]

        with mock.patch.object(Path, "read_text", autospec=True, side_effect=fake_read_text):
            count = verify.validate_traceability(set(files), errors, stack_text=stack, readme_text=readme)
        return count, errors

    def test_repository_traceability_resolves_in_both_directions(self) -> None:
        errors: list[str] = []
        count = verify.validate_traceability(verify.publication_files(), errors)
        self.assertEqual(count, 11)
        self.assertEqual(errors, [])

    def test_unknown_practice_ref_is_rejected(self) -> None:
        _, errors = self.run_check({ROOT / "quality-gate" / "sample.py": "# Refs: P-99\n"})
        self.assertTrue(any("Refs: P-99" in error and "sample.py" in error for error in errors))

    def test_orphaned_practice_id_without_code_or_template_claim_fails(self) -> None:
        files = {ROOT / "quality-gate" / "sample.py": "\n".join(f"# Refs: P-{i:02d}" for i in range(1, 11))}
        _, errors = self.run_check(files)
        self.assertTrue(any("P-11" in error and "no Refs:" in error for error in errors))

    def test_readme_heading_missing_practice_id_fails(self) -> None:
        files = {ROOT / "quality-gate" / "sample.py": "# Refs: P-01, P-02, P-03, P-04, P-05, P-06, P-07, P-08, P-09, P-10, P-11"}
        _, errors = self.run_check(files, readme="### 1. Role 1 (P-01)")
        self.assertTrue(any("README.md" in error for error in errors))

    def test_inline_prose_mention_is_not_treated_as_annotation(self) -> None:
        guide = ROOT / "ADOPT.md"
        files = {
            ROOT / "quality-gate" / "sample.py": "# Refs: P-01, P-02, P-03, P-04, P-05, P-06, P-07, P-08, P-09, P-10, P-11",
            guide: "End ticket-linked commits with `Refs: R-001` or `Refs: P-99`.\n",
        }
        _, errors = self.run_check(files)
        self.assertEqual(errors, [])

    def test_example_requirement_ref_must_match_brief_table(self) -> None:
        example = ROOT / "examples" / "cohesive-adoption.md"
        files = {
            ROOT / "quality-gate" / "sample.py": "# Refs: P-01, P-02, P-03, P-04, P-05, P-06, P-07, P-08, P-09, P-10, P-11",
            example: "| R-001 | Save | J01 |\n# Refs: R-001\n// Refs: R-999\n",
        }
        _, errors = self.run_check(files)
        self.assertTrue(any("Refs: R-999" in error and "cohesive-adoption.md" in error for error in errors))
        self.assertFalse(any("Refs: R-001" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
