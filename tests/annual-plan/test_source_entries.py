"""Unit tests for the annual plan report sources entry rules."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / ".agents" / "skills" / "plan-report" / "assets" / "validate_annual_report.py"
FIXTURE_REPORT = ROOT / "tests" / "annual-plan" / "fixtures" / "expected-report.md"

TITLE_LINE = "- **Title**: Long-term goals note (synthetic)\n"
KIND_LINE = "- **Kind**: own notes\n"
URI_LINE = "- **URI**: tests/annual-plan/fixtures/long-term-goals.md\n"


def run_validator(text):
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch) / "report.md"
        path.write_text(text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(VALIDATOR), str(path)],
            capture_output=True,
            text=True,
        )


def fixture_text():
    return FIXTURE_REPORT.read_text(encoding="utf-8")


class SourceEntryTest(unittest.TestCase):
    def assert_reason(self, text, expected):
        result = run_validator(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: %s\n" % expected)

    def test_fixture_report_exits_zero(self):
        result = run_validator(fixture_text())
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")

    def test_source_entry_missing_title(self):
        self.assert_reason(
            fixture_text().replace(TITLE_LINE, "", 1),
            "source entry is missing field: Title",
        )

    def test_source_entry_missing_kind(self):
        self.assert_reason(
            fixture_text().replace(KIND_LINE, "", 1),
            "source entry is missing field: Kind",
        )

    def test_source_entry_missing_uri(self):
        self.assert_reason(
            fixture_text().replace(URI_LINE, "", 1),
            "source entry is missing field: URI",
        )

    def test_sources_section_holds_prose_line(self):
        self.assert_reason(
            fixture_text().replace(
                "## 2. Sources\n",
                "## 2. Sources\n\nThese sources came from the user.\n",
                1,
            ),
            "unexpected content in sources",
        )

    def test_source_entry_extra_field(self):
        self.assert_reason(
            fixture_text() + "- **Note**: extra content.\n",
            "source entry has unexpected field: Note",
        )


if __name__ == "__main__":
    unittest.main()
