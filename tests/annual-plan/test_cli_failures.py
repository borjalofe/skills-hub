"""Unit tests for the annual plan report validator command line failures."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / ".agents" / "skills" / "plan-report" / "assets" / "validate_annual_report.py"


def run_args(*args):
    return subprocess.run(
        [sys.executable, str(VALIDATOR), *args],
        capture_output=True,
        text=True,
    )


def stderr_lines(result):
    return result.stderr.splitlines()


class CliFailureTest(unittest.TestCase):
    def test_missing_path_argument_prints_usage(self):
        result = run_args()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr, "usage: validate_report.py <report.md>\n"
        )

    def test_nonexistent_path_exits_two_with_one_line(self):
        with tempfile.TemporaryDirectory() as scratch:
            missing = Path(scratch) / "absent.md"
            result = run_args(str(missing))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        lines = stderr_lines(result)
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith("ERROR: cannot read "))
        self.assertNotIn("Traceback", result.stderr)

    @unittest.skipUnless(
        os.name == "posix", "the file mode is POSIX-only"
    )
    def test_unreadable_path_exits_two_with_one_line(self):
        if os.geteuid() == 0:
            self.skipTest("root ignores the file mode")
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "locked.md"
            path.write_text("# Annual plan 2031\n", encoding="utf-8")
            path.chmod(0o000)
            try:
                result = run_args(str(path))
            finally:
                path.chmod(0o600)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        lines = stderr_lines(result)
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith("ERROR: cannot read "))
        self.assertNotIn("Traceback", result.stderr)

    def test_path_with_newline_exits_two_with_one_line(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "report\nname.md"
            result = run_args(str(path))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        lines = stderr_lines(result)
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith("ERROR: cannot read "))
        self.assertNotIn("Traceback", result.stderr)

    def test_invalid_utf8_path_exits_two_with_one_line(self):
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "binary.md"
            path.write_bytes(b"# Annual plan 2031\n\xff\xfe\n")
            result = run_args(str(path))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        lines = stderr_lines(result)
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith("ERROR: cannot decode "))
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
