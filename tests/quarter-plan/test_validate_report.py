"""Unit tests for the quarter plan report structure validator."""

import datetime
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / ".agents" / "skills" / "plan-report" / "assets" / "validate_report.py"
FIXTURE_REPORT = ROOT / ".agents" / "skills" / "plan-report" / "assets" / "fixture" / "expected-report.md"


def run_args(*args):
    return subprocess.run(
        [sys.executable, str(VALIDATOR), *args],
        capture_output=True,
        text=True,
    )


def iso_weeks(year, quarter):
    """Complete ISO weeks of the quarter: Monday and Sunday inside it."""
    first_month = 3 * (quarter - 1) + 1
    start = datetime.date(year, first_month, 1)
    last_month = first_month + 2
    end = datetime.date(year, last_month + 1, 1) - datetime.timedelta(days=1)
    weeks = []
    day = start
    while day <= end:
        if day.weekday() == 0 and day + datetime.timedelta(days=6) <= end:
            weeks.append((day.isocalendar()[1], day, day + datetime.timedelta(days=6)))
        day += datetime.timedelta(days=1)
    return weeks


def week_block(number, monday, sunday):
    return (
        "### ISO week %d (%s to %s)\n\n"
        "- **Title**: Week %d action\n"
        "- **SMART**: Do the week %d action by %s.\n"
        % (number, monday.isoformat(), sunday.isoformat(), number, number, sunday.isoformat())
    )


def report(year, quarter, objectives=1, weeks=None):
    """Build a report that satisfies the template for the given quarter."""
    if weeks is None:
        weeks = iso_weeks(year, quarter)
    last_day = weeks[-1][2].isoformat() if weeks else datetime.date(year, 3 * quarter, 1).isoformat()
    blocks = []
    for index in range(1, objectives + 1):
        blocks.append(
            "### 1.%d Objective %d\n\n"
            "- **Title**: Objective %d\n"
            "- **SMART**: Reach objective %d by %s.\n"
            "- **Criterion**: the smallest step that shows it.\n\n"
            "#### Goal card\n\n"
            "- **Ambitious objective**: the objective at full strength.\n"
            "- **Difficulty**: hard\n"
            "- **Why**: it matters.\n"
            "- **Expected emotion**: ahead of the deadline.\n\n"
            "#### Pre-mortem\n\n"
            "Imagine %s and the objective failed:\n\n"
            "- **Internal risks and mitigation**: one risk, one mitigation.\n"
            "- **Behavioural risks and mitigation**: one risk, one mitigation.\n"
            "- **External risks and mitigation**: one risk, one mitigation.\n" % (index, index, index, index, last_day, last_day)
        )
    return (
        "# Quarter plan %d Q%d\n\n"
        "## 1. Objectives\n\n"
        "%s\n"
        "## 2. Weekly actions\n\n"
        "%s\n"
        "## 3. Sources\n\n"
        "- **Kind**: annual plan\n"
        "- **Title**: Annual plan 2030\n"
        "- **URI**: https://example.test/annual-plan-2030.md\n\n"
        "## 4. Verbatim block\n\n"
        "> One pasted line.\n\n"
        "Source URI: https://example.test/annual-plan-2030.md#block\n"
        % (year, quarter, "\n".join(blocks), "\n".join(week_block(*w) for w in weeks))
    )


class RunMixin:
    def run_report(self, text, name="report.md"):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / name
            path.write_text(text, encoding="utf-8")
            return run_args(str(path))

    def violations(self, text):
        result = self.run_report(text)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, "")
        return result.stderr.splitlines()


class ValidReportTest(unittest.TestCase, RunMixin):
    def test_fixture_report_is_valid(self):
        result = run_args(str(FIXTURE_REPORT))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")

    def test_13_week_quarter_accepts_its_thirteen_weeks(self):
        weeks = iso_weeks(2030, 2)
        self.assertEqual(len(weeks), 13)
        self.assertEqual(weeks[0][0], 14)
        self.assertEqual(weeks[-1][0], 26)
        result = self.run_report(report(2030, 2))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")

    def test_12_week_quarter_accepts_its_twelve_weeks(self):
        weeks = iso_weeks(2031, 1)
        self.assertEqual(len(weeks), 12)
        self.assertEqual(weeks[0][0], 2)
        self.assertEqual(weeks[-1][0], 13)
        result = self.run_report(report(2031, 1))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")

    def test_partial_week_dates_from_the_13_week_quarter_fail_in_the_12_week_quarter(self):
        text = report(2031, 1, weeks=iso_weeks(2030, 2))
        lines = self.violations(text)
        self.assertIn(
            "ERROR: weekly action count is 13, expected 12 complete ISO weeks", lines
        )
        self.assertIn(
            "ERROR: weekly action 1 is ISO week 14 (2030-04-01 to 2030-04-07), "
            "expected ISO week 2 (2031-01-06 to 2031-01-12)",
            lines,
        )

    def test_sources_section_may_be_omitted_when_no_block_is_pasted(self):
        text = report(2031, 1).split("## 3. Sources")[0]
        result = self.run_report(text)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_validator_never_writes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.md"
            text = report(2031, 1)
            path.write_text(text, encoding="utf-8")
            before = sorted(p.name for p in Path(directory).iterdir())
            result = run_args(str(path))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(path.read_text(encoding="utf-8"), text)
            self.assertEqual(sorted(p.name for p in Path(directory).iterdir()), before)


class ObjectiveRejectionTest(unittest.TestCase, RunMixin):
    def test_more_than_five_objectives_is_rejected(self):
        lines = self.violations(report(2031, 1, objectives=6))
        self.assertEqual(lines, ["ERROR: objectives count out of bounds: 6"])

    def test_no_objective_is_rejected(self):
        text = report(2031, 1)
        text = text.replace("### 1.1 Objective 1", "### Not an objective")
        lines = self.violations(text)
        self.assertIn("ERROR: objectives count out of bounds: 0", lines)

    def test_missing_smart_line_is_rejected(self):
        text = report(2031, 1).replace("- **SMART**: Reach objective 1 by 2031-03-30.\n", "")
        lines = self.violations(text)
        self.assertEqual(lines, ["ERROR: objective 1.1 is missing its SMART line"])

    def test_empty_title_line_is_rejected(self):
        text = report(2031, 1).replace("- **Title**: Objective 1\n", "- **Title**:\n")
        lines = self.violations(text)
        self.assertEqual(lines, ["ERROR: objective 1.1 has an empty Title line"])

    def test_goal_card_with_a_fifth_field_is_rejected(self):
        text = report(2031, 1).replace(
            "- **Expected emotion**: ahead of the deadline.\n",
            "- **Expected emotion**: ahead of the deadline.\n- **Deadline**: 31 March.\n",
        )
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: goal card of objective 1.1 has an unexpected field: Deadline"]
        )

    def test_goal_card_missing_a_field_is_rejected(self):
        text = report(2031, 1).replace("- **Expected emotion**: ahead of the deadline.\n", "")
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: goal card of objective 1.1 is missing field: Expected emotion"]
        )

    def test_unknown_difficulty_is_rejected(self):
        text = report(2031, 1).replace("- **Difficulty**: hard\n", "- **Difficulty**: medium\n")
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: goal card of objective 1.1 has an unknown difficulty: medium"]
        )

    def test_pre_mortem_missing_a_risk_class_is_rejected(self):
        text = report(2031, 1).replace(
            "- **External risks and mitigation**: one risk, one mitigation.\n", ""
        )
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: pre-mortem of objective 1.1 is missing: External risks and mitigation"]
        )

    def test_pre_mortem_missing_a_mitigation_is_rejected(self):
        text = report(2031, 1).replace(
            "- **Internal risks and mitigation**: one risk, one mitigation.\n",
            "- **Internal risks and mitigation**:\n",
        )
        lines = self.violations(text)
        self.assertEqual(
            lines,
            ["ERROR: pre-mortem of objective 1.1 has an empty line: Internal risks and mitigation"],
        )


class WeeklyActionRejectionTest(unittest.TestCase, RunMixin):
    def test_missing_last_week_action_is_rejected(self):
        text = report(2031, 1)
        text = text.replace(week_block(*iso_weeks(2031, 1)[-1]), "")
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: weekly action count is 11, expected 12 complete ISO weeks"]
        )

    def test_heading_without_an_iso_week_label_is_rejected(self):
        text = report(2031, 1).replace("### ISO week 13 (2031-03-24 to 2031-03-30)", "### Week 13")
        lines = self.violations(text)
        self.assertIn(
            "ERROR: weekly action heading is not an ISO week label: Week 13", lines
        )

    def test_wrong_sunday_range_is_rejected(self):
        text = report(2031, 1).replace("(2031-03-24 to 2031-03-30)", "(2031-03-24 to 2031-03-31)")
        lines = self.violations(text)
        self.assertEqual(
            lines,
            [
                "ERROR: weekly action 12 is ISO week 13 (2031-03-24 to 2031-03-31), "
                "expected ISO week 13 (2031-03-24 to 2031-03-30)"
            ],
        )

    def test_wrong_week_number_is_rejected(self):
        text = report(2031, 1).replace("### ISO week 13 (2031-03-24 to 2031-03-30)",
                                       "### ISO week 12 (2031-03-24 to 2031-03-30)")
        lines = self.violations(text)
        self.assertEqual(
            lines,
            [
                "ERROR: weekly action 12 is ISO week 12 (2031-03-24 to 2031-03-30), "
                "expected ISO week 13 (2031-03-24 to 2031-03-30)"
            ],
        )

    def test_out_of_order_week_actions_are_rejected(self):
        weeks = iso_weeks(2031, 1)
        swapped = [weeks[1], weeks[0]] + weeks[2:]
        lines = self.violations(report(2031, 1, weeks=swapped))
        self.assertEqual(
            lines,
            [
                "ERROR: weekly action 1 is ISO week 3 (2031-01-13 to 2031-01-19), "
                "expected ISO week 2 (2031-01-06 to 2031-01-12)",
                "ERROR: weekly action 2 is ISO week 2 (2031-01-06 to 2031-01-12), "
                "expected ISO week 3 (2031-01-13 to 2031-01-19)",
            ],
        )

    def test_partial_week_action_at_the_end_is_rejected(self):
        weeks = iso_weeks(2031, 1) + [(14, datetime.date(2031, 3, 31), datetime.date(2031, 4, 6))]
        lines = self.violations(report(2031, 1, weeks=weeks))
        self.assertEqual(
            lines, ["ERROR: weekly action count is 13, expected 12 complete ISO weeks"]
        )

    def test_weekly_action_missing_its_smart_line_is_rejected(self):
        text = report(2031, 1).replace(
            "- **SMART**: Do the week 2 action by 2031-01-12.\n", ""
        )
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: weekly action ISO week 2 is missing its SMART line"]
        )


class SourcesRejectionTest(unittest.TestCase, RunMixin):
    def test_sources_section_missing_while_a_block_is_pasted_is_rejected(self):
        text = report(2031, 1).split("## 3. Sources")[0] + (
            "## 4. Verbatim block\n\n> One pasted line.\n\n"
            "Source URI: https://example.test/annual-plan-2030.md#block\n"
        )
        lines = self.violations(text)
        self.assertEqual(
            lines,
            ["ERROR: sources section is missing while the report pastes a source block"],
        )

    def test_source_entry_missing_its_uri_is_rejected(self):
        text = report(2031, 1).replace(
            "- **URI**: https://example.test/annual-plan-2030.md\n\n## 4.", "\n## 4."
        )
        lines = self.violations(text)
        self.assertEqual(lines, ["ERROR: source entry 1 is missing field: URI"])

    def test_unknown_source_kind_is_rejected(self):
        text = report(2031, 1).replace("- **Kind**: annual plan", "- **Kind**: blog post")
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: source entry has an unknown kind: blog post"]
        )

    def test_empty_sources_section_is_rejected(self):
        text = report(2031, 1).replace(
            "- **Kind**: annual plan\n"
            "- **Title**: Annual plan 2030\n"
            "- **URI**: https://example.test/annual-plan-2030.md\n\n",
            "",
        )
        lines = self.violations(text)
        self.assertEqual(lines, ["ERROR: sources section has no entry"])


class VerbatimBlockRejectionTest(unittest.TestCase, RunMixin):
    def test_pasted_block_outside_the_verbatim_section_is_rejected(self):
        text = report(2031, 1).replace(
            "## 2. Weekly actions", "> A pasted source line.\n\n## 2. Weekly actions"
        )
        lines = self.violations(text)
        self.assertEqual(
            lines,
            ["ERROR: pasted block outside the verbatim block section: > A pasted source line."],
        )

    def test_second_pasted_block_inside_the_section_is_rejected(self):
        text = report(2031, 1).replace(
            "> One pasted line.\n",
            "> One pasted line.\n\n> A second pasted block.\n",
        )
        lines = self.violations(text)
        self.assertEqual(
            lines, ["ERROR: more than one pasted block in the verbatim block section"]
        )

    def test_verbatim_block_without_a_source_uri_is_rejected(self):
        text = report(2031, 1).replace(
            "Source URI: https://example.test/annual-plan-2030.md#block\n", ""
        )
        lines = self.violations(text)
        self.assertEqual(lines, ["ERROR: verbatim block is missing its Source URI line"])

    def test_extra_content_in_the_verbatim_section_is_rejected(self):
        text = report(2031, 1).replace(
            "Source URI: https://example.test/annual-plan-2030.md#block\n",
            "Source URI: https://example.test/annual-plan-2030.md#block\nSome free text.\n",
        )
        lines = self.violations(text)
        self.assertEqual(
            lines,
            ["ERROR: unexpected content in the verbatim block section: Some free text."],
        )


class SectionShapeRejectionTest(unittest.TestCase, RunMixin):
    def test_section_outside_the_template_is_rejected(self):
        lines = self.violations(report(2031, 1) + "\n## 5. Appendix\n\nFree appendix.\n")
        self.assertEqual(lines, ["ERROR: section outside template: 5. Appendix"])

    def test_duplicate_objectives_section_is_rejected(self):
        text = report(2031, 1).replace(
            "## 2. Weekly actions", "## 1. Objectives\n\n## 2. Weekly actions"
        )
        lines = self.violations(text)
        self.assertIn("ERROR: duplicate section: Objectives", lines)
        self.assertIn("ERROR: sections are out of template order", lines)

    def test_missing_weekly_actions_section_is_rejected(self):
        text = report(2031, 1).split("## 2. Weekly actions")[0] + "## 3. Sources"
        text += report(2031, 1).split("## 3. Sources")[1]
        lines = self.violations(text)
        self.assertEqual(lines, ["ERROR: weekly actions section is missing"])

    def test_malformed_title_is_rejected(self):
        text = report(2031, 1).replace("# Quarter plan 2031 Q1", "# Quarter plan 2031")
        lines = self.violations(text)
        self.assertEqual(
            lines,
            ["ERROR: title must read '# Quarter plan <YYYY> Q<1-4>': # Quarter plan 2031"],
        )

    def test_every_violation_is_listed_not_only_the_first(self):
        text = report(2031, 1)
        text = text.replace("- **Difficulty**: hard\n", "- **Difficulty**: medium\n")
        text = text.replace(week_block(*iso_weeks(2031, 1)[-1]), "")
        lines = self.violations(text)
        self.assertEqual(
            lines,
            [
                "ERROR: goal card of objective 1.1 has an unknown difficulty: medium",
                "ERROR: weekly action count is 11, expected 12 complete ISO weeks",
            ],
        )


class CliFailureTest(unittest.TestCase):
    def test_missing_path_argument_prints_usage(self):
        result = run_args()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "usage: validate_report.py <report.md>\n")

    def test_too_many_arguments_prints_usage(self):
        result = run_args("one.md", "two.md")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "usage: validate_report.py <report.md>\n")

    def test_unreadable_path_exits_two(self):
        result = run_args("/no/such/directory/report.md")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr, "ERROR: cannot read /no/such/directory/report.md\n"
        )

    def test_undecodable_file_exits_two(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.md"
            path.write_bytes(b"\xff\xfe not utf-8")
            result = run_args(str(path))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "ERROR: cannot decode %s\n" % path)

    def test_path_with_a_newline_is_printed_escaped(self):
        result = run_args("/no/such/report\nname.md")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr, "ERROR: cannot read '/no/such/report\\nname.md'\n"
        )


if __name__ == "__main__":
    unittest.main()
