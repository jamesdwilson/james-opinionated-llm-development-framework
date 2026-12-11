"""Bidirectional prose-to-code traceability checks for verify_playbook.py.

Refs: P-03, P-10 (STACK.md)
Run: python3 -m unittest discover -s quality-gate -p 'test_*.py'
"""
import importlib.util
from pathlib import Path
import sys
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("verify_playbook", ROOT / "tools" / "verify_playbook.py")
assert SPEC is not None and SPEC.loader is not None
verify = importlib.util.module_from_spec(SPEC)
sys.modules["verify_playbook"] = verify
SPEC.loader.exec_module(verify)

STACK_TEXT = "\n".join(
    f'| <a id="p-{i:02d}"></a>P-{i:02d} | Role {i} | Purpose | Check | Boundary | Source |'
    for i in range(1, 12)
)
README_TEXT = "\n".join(f"### {i}. Role {i} (P-{i:02d})" for i in range(1, 12))
ALL_PRACTICE_REFS = "# Refs: " + ", ".join(f"P-{i:02d}" for i in range(1, 12))
EXAMPLE = ROOT / "examples" / "cohesive-adoption.md"
SAMPLE = ROOT / "quality-gate" / "sample.py"


class VerifyPlaybookTraceabilityTests(unittest.TestCase):
    def build_index(self, files: dict[Path, str], stack: str = STACK_TEXT, readme: str = README_TEXT):
        def fake_read_text(self: Path, *args, **kwargs) -> str:
            if self == verify.ROOT / "STACK.md":
                return stack
            if self == verify.ROOT / "README.md":
                return readme
            return files[self]

        with mock.patch.object(Path, "read_text", autospec=True, side_effect=fake_read_text):
            return verify.build_traceability_index(set(files), stack_text=stack, readme_text=readme)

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

    def test_repository_templates_do_not_reuse_assumption_prefix_for_claims(self) -> None:
        brief = (ROOT / "templates" / "PROJECT_BRIEF.md").read_text(encoding="utf-8")
        verification = (ROOT / "templates" / "VERIFICATION.md").read_text(encoding="utf-8")
        self.assertIn("| A-001 | assumption |", brief)
        self.assertIn("| AC-001 |", verification)
        self.assertNotIn("| A-001 |", verification)

    def test_unknown_practice_ref_is_rejected(self) -> None:
        _, errors = self.run_check({SAMPLE: "# Refs: P-99\n"})
        self.assertTrue(any("Refs: P-99" in error and "sample.py" in error for error in errors))

    def test_orphaned_practice_id_without_code_or_template_claim_fails(self) -> None:
        files = {SAMPLE: "\n".join(f"# Refs: P-{i:02d}" for i in range(1, 11))}
        _, errors = self.run_check(files)
        self.assertTrue(any("P-11" in error and "no Refs:" in error for error in errors))

    def test_readme_heading_missing_practice_id_fails(self) -> None:
        _, errors = self.run_check({SAMPLE: ALL_PRACTICE_REFS}, readme="### 1. Role 1 (P-01)")
        self.assertTrue(any("README.md" in error for error in errors))

    def test_inline_prose_mention_is_not_treated_as_annotation(self) -> None:
        guide = ROOT / "ADOPT.md"
        files = {
            SAMPLE: ALL_PRACTICE_REFS,
            guide: "End ticket-linked commits with `Refs: R-001` or `Refs: P-99`.\n",
        }
        _, errors = self.run_check(files)
        self.assertEqual(errors, [])

    def test_mixed_prefix_refs_resolve_across_code_and_brief(self) -> None:
        _, errors = self.run_check({
            SAMPLE: ALL_PRACTICE_REFS + "\n# Refs: R-001, P-04\n",
            EXAMPLE: '| <a id="r-001"></a>R-001 | Save | J01 |\n',
        })
        self.assertEqual(errors, [])

    def test_unknown_cross_file_requirement_ref_is_rejected(self) -> None:
        _, errors = self.run_check({
            SAMPLE: ALL_PRACTICE_REFS + "\n// Refs: R-999\n",
            EXAMPLE: '| <a id="r-001"></a>R-001 | Save | J01 |\n',
        })
        self.assertTrue(any("Refs: R-999" in error and "sample.py:2" in error for error in errors))

    def test_template_placeholders_do_not_collide_with_real_brief(self) -> None:
        _, errors = self.run_check({
            SAMPLE: ALL_PRACTICE_REFS,
            EXAMPLE: '| <a id="r-001"></a>R-001 | Save | J01 |\n',
            ROOT / "templates" / "PROJECT_BRIEF.md": "| R-001 | `<placeholder>` | J01 |\n",
        })
        self.assertEqual(errors, [])

    def test_duplicate_requirement_definition_is_rejected(self) -> None:
        _, errors = self.run_check({
            SAMPLE: ALL_PRACTICE_REFS,
            EXAMPLE: '| <a id="r-001"></a>R-001 | Save | J01 |\n',
            ROOT / "docs" / "other-brief.md": '| <a id="r-001"></a>R-001 | Other | J02 |\n',
        })
        self.assertTrue(any("R-001" in error and "defined in more than one place" in error for error in errors))

    def test_explicit_anchor_must_match_lowercased_id(self) -> None:
        _, errors = self.run_check({
            SAMPLE: ALL_PRACTICE_REFS,
            EXAMPLE: '| <a id="r-002"></a>R-001 | Save | J01 |\n',
        })
        self.assertTrue(any("r-002" in error and "R-001" in error for error in errors))

    def test_lookup_reports_definition_anchor_and_inbound_file_lines(self) -> None:
        index, errors = self.build_index({
            SAMPLE: ALL_PRACTICE_REFS + "\n# Refs: R-001\n",
            EXAMPLE: "intro\n| <a id=\"r-001\"></a>R-001 | A signed-in customer can save one weekday. | J01 |\n",
        })
        self.assertEqual(errors, [])
        report = index.lookup("R-001")
        self.assertIn("examples/cohesive-adoption.md:2", report)
        self.assertIn("#r-001", report)
        self.assertIn("quality-gate/sample.py:2", report)

    def test_render_index_lists_practices_and_requirements(self) -> None:
        index, errors = self.build_index({
            SAMPLE: ALL_PRACTICE_REFS,
            EXAMPLE: '| <a id="r-001"></a>R-001 | Save | J01 |\n',
        })
        self.assertEqual(errors, [])
        table = index.render_index()
        self.assertIn("P-01", table)
        self.assertIn("R-001", table)


if __name__ == "__main__":
    unittest.main()
