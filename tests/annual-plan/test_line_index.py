"""Unit tests for the report line index stored with subsection lines."""

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / ".agents" / "skills" / "plan-report" / "assets" / "validate_annual_report.py"

SMART_LINE = "- **SMART**: Reach the objective by 31 December 2031."

REPORT = """# Annual plan 2031

Preamble line kept out of the sections.

## 1. Objectives

### 1.1 Objective one

#### SMART

{smart}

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

{smart}

#### Goal card

- **Ambitious goal**: the first step.
- **Difficulty**: easy.
- **Why**: it unblocks the objective.
- **Feeling hoped for on completion**: ready.

#### Pre-mortem

Imagine 31 March 2031 and the step failed:

- **Behavioural risks and mitigation**: one risk, one mitigation.
""".format(smart=SMART_LINE)


def load_validator():
    spec = importlib.util.spec_from_file_location(
        "ap_report_validate_report", VALIDATOR
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class LineIndexTest(unittest.TestCase):
    def test_subsection_content_carries_absolute_report_line_number(self):
        expected = REPORT.splitlines().index(SMART_LINE)
        module = load_validator()
        captured = []
        original = module._analyze_actor

        def spy(actor, kind):
            captured.append(actor)
            return original(actor, kind)

        module._analyze_actor = spy
        try:
            error = module.validate(REPORT)
        finally:
            module._analyze_actor = original
        self.assertIsNone(error)
        objective = captured[0]
        recorded = [
            index
            for index, line in objective["parts"]["smart"]
            if line == SMART_LINE
        ]
        self.assertEqual(recorded, [expected])


if __name__ == "__main__":
    unittest.main()
