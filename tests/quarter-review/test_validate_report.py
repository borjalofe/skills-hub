"""Unit tests for the quarter review report structure validator."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / ".agents" / "skills" / "qr-report" / "assets" / "validate_report.py"

USAGE = "usage: validate_report.py <report.md>\n"

PROVENANCE = (
    "## Provenance\n"
    "\n"
    "- **Quarter**: 2030 Q2\n"
    "- **Language**: Spanish\n"
    "- **Sources**: own notes, /tmp/notes.md\n"
    "- **Approved 20%**: the shipped release; the missed review\n"
    "\n"
)

SECTION_1 = "## 1. Quarter summary\n\nThe quarter closed two releases and lost the review habit.\n\n"
SECTION_2 = "## 2. Milestones\n\n- Shipped the release in week 15.\n\n"
SECTION_5 = (
    "## 5. Positive vs Negative\n"
    "\n"
    "| POSITIVE | NEGATIVE |\n"
    "| --- | --- |\n"
    "| the shipped release | the missed review |\n"
    "\n"
)
SECTION_6 = "## 6. Schedule once a month\n\n- Schedule the release walk-through once a month.\n\n"
SECTION_7 = "## 7. Things to avoid\n\n- Avoid moving the review to next quarter.\n\n"


def lessons(count=1):
    body = "## 3. Lessons learned\n\n"
    for index in range(1, count + 1):
        body += "**Lesson %d.** What lesson %d taught.\n\n" % (index, index)
    return body


def contrast(state="achieved", objective="1.1 Ship the release", evidence="Shipped in week 15.",
             note="The release went out on the planned date."):
    return (
        "## 4. Contrast with the plan\n"
        "\n"
        "### %s\n"
        "\n"
        "- **State**: %s\n"
        "- **Evidence**: %s\n"
        "- **Note**: %s\n"
        "\n" % (objective, state, evidence, note)
    )


def report(lessons_count=1, contrast_section=None, note=False, appendix=True,
           provenance=PROVENANCE):
    """Build a report that satisfies the qr-report template."""
    text = provenance
    if note:
        text += "Contrast omitted: there was no plan and the human declined to state one.\n\n"
    text += SECTION_1
    text += SECTION_2
    if lessons_count:
        text += lessons(lessons_count)
    if contrast_section is None:
        contrast_section = contrast()
    text += contrast_section
    text += SECTION_5
    text += SECTION_6
    text += SECTION_7
    if appendix:
        text += "## Appendix (optional)\n\n- own notes, /tmp/notes.md\n\n"
    return text


def run_args(*args):
    return subprocess.run(
        [sys.executable, str(VALIDATOR), *args],
        capture_output=True,
        text=True,
    )


def run_report(text):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "report.md"
        path.write_text(text, encoding="utf-8")
        return run_args(str(path))


class TemplateRenderingTest(unittest.TestCase):
    def test_template_rendered_report_passes(self):
        result = run_report(report())
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "PASS\n")
        self.assertEqual(result.stderr, "")

    def test_report_without_lessons_section_or_appendix_passes(self):
        result = run_report(report(lessons_count=0, appendix=False))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "PASS\n")
        self.assertEqual(result.stderr, "")

    def test_validator_never_writes_the_report(self):
        text = report()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.md"
            path.write_text(text, encoding="utf-8")
            run_args(str(path))
            self.assertEqual(path.read_text(encoding="utf-8"), text)


class StructureTest(unittest.TestCase):
    def test_eight_sections_fails(self):
        text = report() + "## 8. Extra section\n\nSome text.\n"
        result = run_report(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: section outside template: 8. Extra section\n")

    def test_sections_out_of_order_fails(self):
        text = PROVENANCE + SECTION_1 + SECTION_5 + SECTION_2 + SECTION_6 + SECTION_7 + contrast()
        result = run_report(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("ERROR: sections are out of template order\n", result.stderr)

    def test_duplicate_section_fails(self):
        text = report() + SECTION_1
        result = run_report(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: duplicate section: Quarter summary\n")

    def test_provenance_field_missing_fails(self):
        provenance = PROVENANCE.replace("- **Language**: Spanish\n", "")
        result = run_report(report(provenance=provenance))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: provenance field is missing: Language\n")

    def test_provenance_field_empty_fails(self):
        provenance = PROVENANCE.replace("2030 Q2", "")
        result = run_report(report(provenance=provenance))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr, "ERROR: provenance field is empty: Quarter\n")

    def test_positive_table_without_rows_fails(self):
        text = report().replace("| the shipped release | the missed review |\n", "")
        result = run_report(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: positive vs negative table has no data row\n")


class LessonTest(unittest.TestCase):
    def test_lesson_without_bold_title_fails(self):
        text = report(lessons_count=0) + ""
        text = text.replace(
            SECTION_2,
            SECTION_2 + "## 3. Lessons learned\n\nA lesson with no bold title.\n\n",
        )
        result = run_report(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "ERROR: lesson 1 has no bold title followed by prose: A lesson with no bold title.\n",
        )

    def test_lesson_split_in_two_paragraphs_fails(self):
        split = "## 3. Lessons learned\n\n**Lesson 1.** First half.\n\nSecond paragraph.\n\n"
        text = report(lessons_count=0).replace(SECTION_2, SECTION_2 + split)
        result = run_report(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "ERROR: lesson 2 has no bold title followed by prose: Second paragraph.\n",
        )

    def test_eleven_lessons_fails(self):
        result = run_report(report(lessons_count=11))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: lessons section has 11 lessons; at most 10 are allowed\n")

    def test_empty_lessons_section_fails(self):
        text = report(lessons_count=0).replace(SECTION_2, SECTION_2 + "## 3. Lessons learned\n\n")
        result = run_report(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "ERROR: lessons section has no lesson; omit the heading and body when none survives\n",
        )


class ContrastTest(unittest.TestCase):
    def test_contrast_block_missing_state_fails(self):
        section = contrast().replace("- **State**: achieved\n", "")
        result = run_report(report(contrast_section=section))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "ERROR: contrast block 1.1 Ship the release is missing its State\n",
        )

    def test_state_outside_allowed_set_fails(self):
        result = run_report(report(contrast_section=contrast(state="mostly done")))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "ERROR: contrast block 1.1 Ship the release has state outside achieved, partial "
            "or not achieved: mostly done\n",
        )

    def test_contrast_block_missing_evidence_fails(self):
        section = contrast().replace("- **Evidence**: Shipped in week 15.\n", "")
        result = run_report(report(contrast_section=section))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr, "ERROR: contrast block 1.1 Ship the release is missing its Evidence\n")

    def test_contrast_section_missing_without_note_fails(self):
        result = run_report(report(contrast_section=""))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "ERROR: contrast section is missing and no 'Contrast omitted:' note explains why\n",
        )

    def test_contrast_section_missing_with_note_passes(self):
        result = run_report(report(contrast_section="", note=True))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "PASS\n")
        self.assertEqual(result.stderr, "")

    def test_contrast_section_and_note_together_fail(self):
        result = run_report(report(note=True))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "ERROR: report carries both the contrast section and a 'Contrast omitted:' note\n",
        )


class ExitCodeTest(unittest.TestCase):
    def test_usage_without_argument_is_exit_2(self):
        result = run_args()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, USAGE)

    def test_usage_with_two_arguments_is_exit_2(self):
        result = run_args("a.md", "b.md")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, USAGE)

    def test_missing_path_is_exit_2(self):
        result = run_args("/nonexistent/report.md")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: cannot read /nonexistent/report.md\n")

    def test_undecodable_path_is_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.md"
            path.write_bytes(b"\xff\xfe not utf-8")
            result = run_args(str(path))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: cannot decode %s\n" % path)

    def test_path_with_newline_is_shown_with_repr(self):
        weird = "bad\npath.md"
        result = run_args(weird)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: cannot read %r\n" % weird)


if __name__ == "__main__":
    unittest.main()
