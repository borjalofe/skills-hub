"""Unit tests for the Past Year Review report structure validator (stdlib unittest)."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALIDATOR = HERE / "validate_report.py"
TEMPLATE = HERE.parents[1] / ".agents/skills/pyr-report/assets/report-template.md"

GOOD = "# Past Year Review 2026\n\n## Provenance\n\n- **Window**: 2026-01-01 to 2026-12-31.\n- **Language**: English.\n- **Sources**: notes (tests/past-year-review/fixture/notes.md).\n- **Approved 20%**: morning run, mindset change.\n\n## 1. Year summary\n\nThe year ran on a morning streak and one mindset change.\n\n## 2. Milestones\n\n- Shipped the side project prototype.\n\n## 3. Lessons learned\n\n**Keep the streak.** The morning run held for the whole year.\n\n**Name the complaint.** The 9am meeting killed deep work until it moved.\n\n## 4. Contrast with the annual plan\n\n- **Objective**: run a morning streak.\n  - **State**: achieved\n  - **Evidence**: streak alive in December.\n  - **Note**: kept with two misses.\n\n## 5. Positive vs Negative\n\n| POSITIVE | NEGATIVE |\n| --- | --- |\n| morning run | office noise |\n\n## 6. Schedule once a month\n\n- Review the streak once a month.\n\n## 7. Things to avoid\n\n- Avoid meetings before 9am.\n\n## Appendix (optional)\n\nNone.\n"


def run(text, *extra):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "report.md"
        path.write_text(text, encoding="utf-8")
        before = path.read_text(encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), str(path), *extra],
            capture_output=True,
            text=True,
        )
        after = path.read_text(encoding="utf-8")
    return result, before == after


class ValidatorTest(unittest.TestCase):
    def assert_pass(self, text, *extra):
        result, unchanged = run(text, *extra)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "PASS\n")
        self.assertEqual(result.stderr, "")
        self.assertTrue(unchanged)

    def assert_fail(self, text, *extra):
        result, unchanged = run(text, *extra)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertEqual(result.stdout, "")
        lines = result.stderr.splitlines()
        self.assertEqual(len(lines), 1, result.stderr)
        self.assertTrue(lines[0].startswith("ERROR: "), result.stderr)
        self.assertTrue(unchanged)
        return lines[0]

    def test_good_report_passes(self):
        self.assert_pass(GOOD)

    def test_good_report_matches_template_structure(self):
        template = TEMPLATE.read_text(encoding="utf-8")
        for label in ("Window", "Language", "Sources", "Approved 20%"):
            self.assertIn("**" + label + "**", template)
            self.assertIn("**" + label + "**", GOOD)
        for heading in re.findall(r"^## (?:\d\. .*|Appendix.*)$", template, re.M):
            base = heading.split(" (")[0]
            self.assertIn(base, GOOD)

    def test_missing_each_required_section_fails(self):
        cases = {
            "1": re.sub(r"## 1\. Year summary[\s\S]*?(?=## 2\.)", "", GOOD),
            "2": re.sub(r"## 2\. Milestones[\s\S]*?(?=## 3\.)", "", GOOD),
            "5": re.sub(r"## 5\. Positive vs Negative[\s\S]*?(?=## 6\.)", "", GOOD),
            "6": re.sub(r"## 6\. Schedule once a month[\s\S]*?(?=## 7\.)", "", GOOD),
            "7": re.sub(r"## 7\. Things to avoid[\s\S]*?(?=## Appendix)", "", GOOD),
        }
        for num, text in cases.items():
            with self.subTest(section=num):
                self.assert_fail(text)

    def test_section_5_without_table_fails(self):
        self.assert_fail(GOOD.replace("| POSITIVE | NEGATIVE |\n| --- | --- |\n| morning run | office noise |", "no table here."))

    def test_provenance_missing_each_field_fails(self):
        for line in ("- **Window**: 2026-01-01 to 2026-12-31.\n",
                     "- **Language**: English.\n",
                     "- **Sources**: notes (tests/past-year-review/fixture/notes.md).\n",
                     "- **Approved 20%**: morning run, mindset change.\n"):
            with self.subTest(field=line.strip()):
                self.assert_fail(GOOD.replace(line, ""))

    def test_section_1_two_paragraphs_fails(self):
        self.assert_fail(GOOD.replace("The year ran on a morning streak and one mindset change.",
                                      "The year ran on a morning streak.\n\nIt also had one mindset change."))

    def test_sections_6_and_7_need_a_rule(self):
        self.assert_fail(GOOD.replace("- Review the streak once a month.\n", ""))
        self.assert_fail(GOOD.replace("- Avoid meetings before 9am.\n", ""))

    def test_verbatim_raw_source_block_fails(self):
        self.assert_fail(GOOD.replace("## 6. Schedule once a month",
                                      "## 6. Schedule once a month\n\n> raw source text pasted verbatim"))

    def test_contrast_block_missing_state_fails(self):
        self.assert_fail(GOOD.replace("  - **State**: achieved\n", ""))

    def test_contrast_block_invalid_state_fails(self):
        self.assert_fail(GOOD.replace("- **State**: achieved", "- **State**: done"))

    def test_contrast_absent_without_note_fails(self):
        self.assert_fail(re.sub(r"## 4\. Contrast[\s\S]*?(?=## 5\.)", "", GOOD))

    def test_contrast_absent_with_note_passes(self):
        text = re.sub(r"## 4\. Contrast[\s\S]*?(?=## 5\.)",
                      "No contrast: there was no plan and the human declined to state one.\n\n", GOOD)
        self.assert_pass(text)

    def test_more_than_10_lessons_fails(self):
        body = "\n\n".join("**Lesson %d.** Prose." % i for i in range(1, 12))
        text = re.sub(r"## 3\. Lessons learned[\s\S]*?(?=## 4\.)", "## 3. Lessons learned\n\n" + body + "\n\n", GOOD)
        self.assert_fail(text)

    def test_lesson_without_bold_title_fails(self):
        self.assert_fail(GOOD.replace("**Keep the streak.** The morning run held for the whole year.",
                                      "Keep the streak through the whole year."))

    def test_lesson_split_in_two_paragraphs_fails(self):
        self.assert_fail(GOOD.replace("**Keep the streak.** The morning run held for the whole year.",
                                      "**Keep the streak.**\n\nThe morning run held for the whole year."))

    def test_lessons_section_out_of_position_fails(self):
        text = GOOD.replace("## 2. Milestones", "## 2. Milestones").replace(
            "## 2. Milestones\n\n- Shipped the side project prototype.\n\n", "")
        text = text.replace("## 4. Contrast with the annual plan",
                            "## 2. Milestones\n\n- Shipped the side project prototype.\n\n## 4. Contrast with the annual plan")
        self.assert_fail(text)

    def test_no_lessons_section_passes_when_none_supplied(self):
        text = re.sub(r"## 3\. Lessons learned[\s\S]*?(?=## 4\.)", "", GOOD)
        self.assert_pass(text)
        self.assert_pass(text, "--lessons", "0")

    def test_no_lessons_section_fails_when_lessons_supplied(self):
        text = re.sub(r"## 3\. Lessons learned[\s\S]*?(?=## 4\.)", "", GOOD)
        self.assert_fail(text, "--lessons", "2")

    def test_missing_file_fails(self):
        result = subprocess.run([sys.executable, str(VALIDATOR), str(HERE / "nope.md")],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.startswith("ERROR: "))


if __name__ == "__main__":
    unittest.main()
