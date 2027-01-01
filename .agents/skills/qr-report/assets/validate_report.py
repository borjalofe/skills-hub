#!/usr/bin/env python3
"""Deterministic structure validator for a quarter review report.

Invocation: python3 validate_report.py <report.md>

Usage and exit codes:

- Exit 0 with "PASS" on stdout and nothing on stderr when the report
  satisfies the qr-report template: one report per file, the provenance
  header carrying the four fields (Quarter, Language, Sources, Approved
  20%), the seven numbered sections in order with no section outside the
  template and no section repeated, a non-empty body in sections 1, 2, 5,
  6 and 7, the positive vs negative table with at least one data row,
  section 3 carrying 1 to 10 lessons each as one paragraph with a bold
  title followed by prose (or absent when no lesson survives), and
  section 4 carrying one contrast block per objective with its State,
  Evidence and Note, State being achieved, partial or not achieved (or
  absent with a "Contrast omitted: <reason>" note when there was no plan).

- Exit 1 with one line "ERROR: <violation>" on stderr per violation, in
  report order, when the report breaks one or more rules. Every violation
  found is listed, not only the first one.

- Exit 2 with the usage line on stderr when the argument count is wrong,
  or with one "ERROR: <reason>" line on stderr when the report path
  cannot be read or decoded.

The validator only reads the report; it never writes to any file.
"""

import re
import sys

SECTIONS = (
    ("Provenance", re.compile(r"^##\s+Provenance\s*$")),
    ("Quarter summary", re.compile(r"^##\s+1\.\s+Quarter summary\s*$")),
    ("Milestones", re.compile(r"^##\s+2\.\s+Milestones\s*$")),
    ("Lessons learned", re.compile(r"^##\s+3\.\s+Lessons learned\s*$")),
    ("Contrast with the plan", re.compile(r"^##\s+4\.\s+Contrast with the plan\s*$")),
    ("Positive vs Negative", re.compile(r"^##\s+5\.\s+Positive vs Negative\s*$")),
    ("Schedule once a month", re.compile(r"^##\s+6\.\s+Schedule once a month\s*$")),
    ("Things to avoid", re.compile(r"^##\s+7\.\s+Things to avoid\s*$")),
    ("Appendix", re.compile(r"^##\s+Appendix(?:\s+\(optional\))?\s*$")),
)

PROVENANCE_FIELDS = ("Quarter", "Language", "Sources", "Approved 20%")
FIELD_RE = re.compile(r"^-\s+\*\*([^*]+)\*\*\s*:\s*(.*?)\s*$")
LESSON_RE = re.compile(r"^\*\*([^*]+?)\*\*\.?\s*(.*)$")
OMISSION_RE = re.compile(r"^Contrast omitted:\s*(\S.*)$")
BLOCK_HEADING_RE = re.compile(r"^###\s+(\S.*?)\s*$")
TABLE_HEADER_RE = re.compile(r"^\|\s*POSITIVE\s*\|\s*NEGATIVE\s*\|\s*$")
TABLE_RULE_RE = re.compile(r"^\|\s*[-: ]+\|\s*[-: ]+\|\s*$")

STATES = ("achieved", "partial", "not achieved")
REQUIRED_SECTIONS = (
    "Provenance",
    "Quarter summary",
    "Milestones",
    "Positive vs Negative",
    "Schedule once a month",
    "Things to avoid",
)


def _split_sections(lines):
    """Group report lines under their level-2 headings.

    Each stored line keeps its zero-based absolute index in the report.
    """
    sections = []
    current = None
    for index, line in enumerate(lines):
        if line.startswith("## "):
            current = {"heading": line.strip(), "lines": []}
            sections.append(current)
        elif current is not None:
            current["lines"].append((index, line))
    return sections


def _paragraphs(lines):
    """Group non-blank lines into blank-line separated paragraphs."""
    paragraphs = []
    block = []
    for _, line in lines:
        if line.strip():
            block.append(line.strip())
        elif block:
            paragraphs.append(block)
            block = []
    if block:
        paragraphs.append(block)
    return paragraphs


def _check_provenance(section, violations):
    seen = {}
    for _, line in section["lines"]:
        match = FIELD_RE.match(line.strip())
        if not match:
            continue
        name = match.group(1).strip()
        if name in PROVENANCE_FIELDS:
            seen.setdefault(name, []).append(match.group(2).strip())
    for name in PROVENANCE_FIELDS:
        values = seen.get(name, [])
        if not values:
            violations.append("provenance field is missing: %s" % name)
        elif len(values) > 1:
            violations.append("provenance field is repeated: %s" % name)
        elif not values[0]:
            violations.append("provenance field is empty: %s" % name)
    for _, line in section["lines"]:
        text = line.strip()
        if not text or OMISSION_RE.match(text):
            continue
        match = FIELD_RE.match(text)
        if not match:
            violations.append("unexpected content in the provenance header: %s" % text)
        elif match.group(1).strip() not in PROVENANCE_FIELDS:
            violations.append("provenance field outside the template: %s" % match.group(1).strip())


def _check_body(name, section, violations):
    if not any(line.strip() for _, line in section["lines"]):
        violations.append("section body is empty: %s" % name)


def _check_positive_table(section, violations):
    rows = []
    header_seen = False
    for _, line in section["lines"]:
        text = line.strip()
        if not text:
            continue
        if TABLE_HEADER_RE.match(text):
            header_seen = True
            continue
        if TABLE_RULE_RE.match(text):
            continue
        if text.startswith("|") and header_seen:
            rows.append(text)
        elif not text.startswith("|"):
            violations.append("unexpected content outside the table: %s" % text)
    if not header_seen:
        violations.append("positive vs negative table header is missing")
    elif not rows:
        violations.append("positive vs negative table has no data row")


def _check_lessons(section, violations):
    paragraphs = _paragraphs(section["lines"])
    if not paragraphs:
        violations.append("lessons section has no lesson; omit the heading and body when none survives")
        return
    if len(paragraphs) > 10:
        violations.append("lessons section has %d lessons; at most 10 are allowed" % len(paragraphs))
    for number, paragraph in enumerate(paragraphs, start=1):
        first = paragraph[0]
        match = LESSON_RE.match(first)
        if not match:
            violations.append("lesson %d has no bold title followed by prose: %s" % (number, first))
            continue
        if not match.group(1).strip():
            violations.append("lesson %d has an empty bold title" % number)
        prose = match.group(2).strip()
        rest = " ".join(paragraph[1:]).strip()
        if not prose and not rest:
            violations.append("lesson %d has no prose after its bold title" % number)


def _check_contrast(section, violations):
    blocks = []
    current = None
    for _, line in section["lines"]:
        heading = BLOCK_HEADING_RE.match(line)
        if heading:
            name = heading.group(1).strip()
            current = {"objective": name, "fields": {}}
            blocks.append(current)
            continue
        text = line.strip()
        if not text:
            continue
        if current is None:
            violations.append("unexpected content before the first contrast block: %s" % text)
            continue
        match = FIELD_RE.match(text)
        if not match:
            violations.append("unexpected content inside contrast block %s: %s" % (current["objective"], text))
            continue
        field = match.group(1).strip()
        value = match.group(2).strip()
        if field not in ("State", "Evidence", "Note"):
            violations.append("field outside the contrast block template: %s" % field)
            continue
        if field in current["fields"]:
            violations.append("contrast field repeated in block %s: %s" % (current["objective"], field))
            continue
        current["fields"][field] = value
    if not blocks:
        violations.append("contrast section has no block")
    for block in blocks:
        objective = block["objective"]
        fields = block["fields"]
        for field in ("State", "Evidence", "Note"):
            if field not in fields:
                violations.append("contrast block %s is missing its %s" % (objective, field))
            elif not fields[field]:
                violations.append("contrast block %s has an empty %s" % (objective, field))
        state = fields.get("State")
        if state and state not in STATES:
            violations.append(
                "contrast block %s has state outside achieved, partial or not achieved: %s"
                % (objective, state)
            )


def validate(text):
    """Return the list of rule violations in the report, empty when valid."""
    lines = text.splitlines()
    violations = []

    sections = _split_sections(lines)
    first_section_index = min(
        (index for index, line in enumerate(lines) if line.startswith("## ")), default=len(lines)
    )
    for line in lines[:first_section_index]:
        if line.strip() and not OMISSION_RE.match(line.strip()):
            violations.append("unexpected content outside the report sections: %s" % line.strip())

    known = []
    for section in sections:
        heading = section["heading"]
        found = [name for name, pattern in SECTIONS if pattern.match(heading)]
        if not found:
            violations.append("section outside template: %s" % heading[3:].strip())
            continue
        known.append(found[0])

    for name, _ in SECTIONS:
        if known.count(name) > 1:
            violations.append("duplicate section: %s" % name)
    order = [name for name, _ in SECTIONS if name in known]
    deduped = [name for index, name in enumerate(known) if name not in known[:index]]
    if deduped != order:
        violations.append("sections are out of template order")

    by_name = {}
    for section in sections:
        for name, pattern in SECTIONS:
            if pattern.match(section["heading"]):
                by_name.setdefault(name, section)

    for name in REQUIRED_SECTIONS:
        if name not in by_name:
            violations.append("%s section is missing" % name)

    if "Provenance" in by_name:
        _check_provenance(by_name["Provenance"], violations)

    for name in ("Quarter summary", "Milestones", "Schedule once a month", "Things to avoid"):
        if name in by_name:
            _check_body(name, by_name[name], violations)

    if "Positive vs Negative" in by_name:
        _check_positive_table(by_name["Positive vs Negative"], violations)
    if "Lessons learned" in by_name:
        _check_lessons(by_name["Lessons learned"], violations)

    omission_lines = []
    for index, line in enumerate(lines):
        match = OMISSION_RE.match(line.strip())
        if match:
            omission_lines.append((index, match.group(1).strip()))

    if "Contrast with the plan" in by_name:
        _check_contrast(by_name["Contrast with the plan"], violations)
        if omission_lines:
            violations.append(
                "report carries both the contrast section and a 'Contrast omitted:' note"
            )
    else:
        if not omission_lines:
            violations.append(
                "contrast section is missing and no 'Contrast omitted:' note explains why"
            )
        elif len(omission_lines) > 1:
            violations.append("the 'Contrast omitted:' note is repeated")
        elif not omission_lines[0][1]:
            violations.append("the 'Contrast omitted:' note is empty")

    for section in sections:
        if section is by_name.get("Provenance"):
            continue
        for _, line in section["lines"]:
            if line.strip().startswith("Contrast omitted:"):
                violations.append(
                    "the 'Contrast omitted:' note belongs in the provenance header or above the first section"
                )

    return violations


def main(argv):
    if len(argv) != 2:
        print("usage: validate_report.py <report.md>", file=sys.stderr)
        return 2
    shown_path = argv[1]
    if "\n" in shown_path or "\r" in shown_path:
        shown_path = repr(shown_path)
    try:
        with open(argv[1], encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        print("ERROR: cannot read %s" % shown_path, file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print("ERROR: cannot decode %s" % shown_path, file=sys.stderr)
        return 2
    violations = validate(text)
    if violations:
        for violation in violations:
            print("ERROR: %s" % violation, file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
