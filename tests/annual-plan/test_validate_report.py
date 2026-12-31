"""Unit tests for the annual plan report structure validator."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / ".agents" / "skills" / "ap-report" / "scripts" / "validate_report.py"
FIXTURE_REPORT = ROOT / "tests" / "annual-plan" / "fixtures" / "expected-report.md"

VALID = """# Annual plan 2031

## 1. Objectives

### 1.1 Objective one

#### SMART

- **SMART**: Reach the objective by 31 December 2031.

#### Goal card

- **Ambitious goal**: the objective at full strength.
- **Difficulty**: hard.
- **Why**: it matters.
- **Feeling hoped for on completion**: calm.

#### Pre-mortem

Imagine 31 December 2031 and the goal failed:

- **Internal risks and mitigation**: one risk, one mitigation.

#### 1.1.1 Sub-objective one

#### SMART

- **SMART**: Reach the step by 31 March 2031.

#### Goal card

- **Ambitious goal**: the first step.
- **Difficulty**: easy.
- **Why**: it unblocks the objective.
- **Feeling hoped for on completion**: ready.

#### Pre-mortem

Imagine 31 March 2031 and the step failed:

- **Behavioural risks and mitigation**: one risk, one mitigation.

## 2. Sources

- **Title**: Own notes
- **Kind**: own notes
- **URI**: notes.md
"""

OBJECTIVE_MARKER = "### 1.1 Objective one"
SUB_MARKER = "#### 1.1.1 Sub-objective one"
SOURCES_MARKER = "## 2. Sources"


def run_validator(text):
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch) / "report.md"
        path.write_text(text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(VALIDATOR), str(path)],
            capture_output=True,
            text=True,
        )


def run_fixture():
    return subprocess.run(
        [sys.executable, str(VALIDATOR), str(FIXTURE_REPORT)],
        capture_output=True,
        text=True,
    )


class ValidReportTest(unittest.TestCase):
    def test_fixture_report_exits_zero_with_empty_stderr(self):
        result = run_fixture()
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.stdout, "")

    def test_minimal_valid_report_exits_zero(self):
        result = run_validator(VALID)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")


class FailureReasonTest(unittest.TestCase):
    def assert_reason(self, text, expected):
        result = run_validator(text)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "ERROR: %s\n" % expected)

    def test_missing_objectives_section(self):
        text = VALID.replace("## 1. Objectives\n", "")
        text = text.split(OBJECTIVE_MARKER)[0] + SOURCES_MARKER + text.split(SOURCES_MARKER)[1]
        self.assert_reason(text, "objectives section is missing")

    def test_no_objectives(self):
        head, rest = VALID.split("## 1. Objectives\n")
        sources = rest.split(SOURCES_MARKER)[1]
        self.assert_reason(head + "## 1. Objectives\n\n" + SOURCES_MARKER + sources,
                           "objectives count out of bounds: 0")

    def test_too_many_objectives(self):
        block = VALID.split("## 1. Objectives\n")[1].split(SOURCES_MARKER)[0]
        head = VALID.split("## 1. Objectives\n")[0]
        sources = VALID.split(SOURCES_MARKER)[1]
        self.assert_reason(
            head + "## 1. Objectives\n" + block * 6 + SOURCES_MARKER + sources,
            "objectives count out of bounds: 6",
        )

    def test_objective_missing_title(self):
        self.assert_reason(
            VALID.replace(OBJECTIVE_MARKER, "### 1.1"),
            "objective is missing its title",
        )

    def test_objective_missing_smart(self):
        start = VALID.index("#### SMART")
        end = VALID.index("#### Goal card", start)
        self.assert_reason(
            VALID[:start] + VALID[end:],
            "objective is missing a SMART subsection",
        )

    def test_objective_missing_goal_card(self):
        start = VALID.index("#### Goal card")
        end = VALID.index("#### Pre-mortem", start)
        self.assert_reason(
            VALID[:start] + VALID[end:],
            "objective is missing a goal card subsection",
        )

    def test_objective_missing_pre_mortem(self):
        start = VALID.index("#### Pre-mortem")
        end = VALID.index(SUB_MARKER, start)
        self.assert_reason(
            VALID[:start] + VALID[end:],
            "objective is missing a pre-mortem subsection",
        )

    def test_objective_without_sub_objectives(self):
        start = VALID.index(SUB_MARKER)
        end = VALID.index(SOURCES_MARKER, start)
        self.assert_reason(
            VALID[:start] + VALID[end:],
            "objective has no sub-objectives",
        )

    def test_objective_with_too_many_sub_objectives(self):
        start = VALID.index(SUB_MARKER)
        end = VALID.index(SOURCES_MARKER, start)
        block = VALID[start:end]
        self.assert_reason(
            VALID[:start] + block * 5 + VALID[end:],
            "objective has more than 4 sub-objectives: 5",
        )

    def test_sub_objective_missing_title(self):
        self.assert_reason(
            VALID.replace(SUB_MARKER, "#### 1.1.1"),
            "sub-objective is missing its title",
        )

    def test_sub_objective_missing_smart(self):
        start = VALID.index("#### SMART", VALID.index(SUB_MARKER))
        end = VALID.index("#### Goal card", start)
        self.assert_reason(
            VALID[:start] + VALID[end:],
            "sub-objective is missing a SMART subsection",
        )

    def test_sub_objective_missing_goal_card(self):
        start = VALID.index("#### Goal card", VALID.index(SUB_MARKER))
        end = VALID.index("#### Pre-mortem", start)
        self.assert_reason(
            VALID[:start] + VALID[end:],
            "sub-objective is missing a goal card subsection",
        )

    def test_sub_objective_missing_pre_mortem(self):
        start = VALID.index("#### Pre-mortem", VALID.index(SUB_MARKER))
        end = VALID.index(SOURCES_MARKER, start)
        self.assert_reason(
            VALID[:start] + VALID[end:],
            "sub-objective is missing a pre-mortem subsection",
        )

    def test_goal_card_missing_ambitious_goal(self):
        self.assert_reason(
            VALID.replace("- **Ambitious goal**: the objective at full strength.\n", "", 1),
            "goal card is missing field: ambitious goal",
        )

    def test_goal_card_missing_difficulty(self):
        self.assert_reason(
            VALID.replace("- **Difficulty**: hard.\n", "", 1),
            "goal card is missing field: difficulty",
        )

    def test_goal_card_missing_why(self):
        self.assert_reason(
            VALID.replace("- **Why**: it matters.\n", "", 1),
            "goal card is missing field: why",
        )

    def test_goal_card_missing_feeling(self):
        self.assert_reason(
            VALID.replace("- **Feeling hoped for on completion**: calm.\n", "", 1),
            "goal card is missing field: feeling hoped for on completion",
        )

    def test_pre_mortem_holds_no_risk_entry(self):
        self.assert_reason(
            VALID.replace("- **Internal risks and mitigation**: one risk, one mitigation.\n", "", 1),
            "pre-mortem has no risk entry",
        )

    def test_section_outside_template(self):
        self.assert_reason(
            VALID + "\n## 3. Appendix\n\nSome text.\n",
            "section outside template: 3. Appendix",
        )

    def test_duplicate_objectives_section(self):
        self.assert_reason(
            VALID + "\n## 1. Objectives\n",
            "duplicate section: Objectives",
        )

    def test_duplicate_sources_section(self):
        self.assert_reason(
            VALID + "\n## 2. Sources\n",
            "duplicate section: Sources",
        )

    def test_unexpected_content_before_first_objective(self):
        self.assert_reason(
            VALID.replace(
                OBJECTIVE_MARKER, "A stray paragraph.\n\n" + OBJECTIVE_MARKER
            ),
            "unexpected content before the first objective",
        )

    def test_source_entry_extra_field(self):
        self.assert_reason(
            VALID + "- **Note**: extra content.\n",
            "source entry has unexpected field: Note",
        )


if __name__ == "__main__":
    unittest.main()
