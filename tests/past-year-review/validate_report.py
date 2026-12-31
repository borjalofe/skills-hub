#!/usr/bin/env python3
"""Deterministic structure validator for the Past Year Review report.

Usage:
    python3 validate_report.py REPORT [--lessons N]

Exit codes:
    0  the report satisfies the structure: PASS on stdout, empty stderr.
    1  the report violates the structure: one ERROR line on stderr, empty stdout.
    2  command line usage error.

Conventions the validator reads:
    - Provenance header under "## Provenance" with the fields Window, Language,
      Sources and Approved 20%, each with a non-empty value.
    - Sections 1, 2, 5, 6 and 7 always present, in order, with the template names;
      sections 3 and 4 optional and in position.
    - Section 1 holds exactly one paragraph.
    - Section 3 holds 1 to 10 paragraphs, each starting with a bold title followed
      by prose; absent only when no lesson was supplied (--lessons 0, the default).
    - Section 4 holds one block per planned objective, each with State (achieved,
      partial or not achieved), Evidence and Note; absent only with a line that
      starts with "No contrast:" stating why.
    - Section 5 holds a two-column POSITIVE vs NEGATIVE table with at least one row.
    - Sections 6 and 7 hold at least one content line each.
    - No line starts with ">" (a verbatim raw source block).
    - The validator never writes: a rejected report leaves the file untouched.
"""
import argparse
import re
import sys
from pathlib import Path

REQUIRED = {
    1: "Year summary",
    2: "Milestones",
    5: "Positive vs Negative",
    6: "Schedule once a month",
    7: "Things to avoid",
}
OPTIONAL_TITLES = {3: "Lessons learned", 4: "Contrast with the annual plan"}
HEADER_FIELDS = ("Window", "Language", "Sources", "Approved 20%")
STATES = ("achieved", "partial", "not achieved")
BOLD_TITLE = re.compile(r"^\*\*[^*\n]+\*\*\s*\S")


def split_sections(text):
    sections = []
    current = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.*)$", line)
        if m:
            title = m.group(1).strip()
            num = re.match(r"^(\d+)\.\s+(.*)$", title)
            current = {
                "number": int(num.group(1)) if num else None,
                "title": num.group(2).strip() if num else title,
                "lines": [],
            }
            sections.append(current)
        elif re.match(r"(?i)^no contrast\b", line.strip()):
            sections.append({"number": None, "title": "No contrast note", "lines": [line.strip()]})
            current = None
        elif current is not None:
            current["lines"].append(line)
    return sections


def paragraphs(lines):
    out, buf = [], []
    for line in lines:
        if line.strip():
            buf.append(line.strip())
        elif buf:
            out.append(" ".join(buf))
            buf = []
    if buf:
        out.append(" ".join(buf))
    return out


def validate(text, lessons_supplied):
    errors = []

    for line in text.splitlines():
        if line.lstrip().startswith(">"):
            errors.append("verbatim raw source block found")
            break

    sections = split_sections(text)
    numbered = [s for s in sections if s["number"] is not None]
    numbers = [s["number"] for s in numbered]

    if numbers != sorted(numbers):
        errors.append("sections are out of order")

    for num, name in REQUIRED.items():
        if num not in numbers:
            errors.append("missing section %d (%s)" % (num, name))
    for num in numbers:
        title = numbered[numbers.index(num)]["title"]
        if num in REQUIRED and title != REQUIRED[num]:
            errors.append("section %d has the wrong title" % num)
        if num in OPTIONAL_TITLES and title != OPTIONAL_TITLES[num]:
            errors.append("section %d has the wrong title" % num)

    provenance = [s for s in sections if s["title"] == "Provenance"]
    if not provenance:
        errors.append("missing provenance header")
    else:
        body = "\n".join(provenance[0]["lines"])
        for field in HEADER_FIELDS:
            m = re.search(r"\*\*" + re.escape(field) + r"\*\*\s*:\s*(.*)", body)
            if not m or not m.group(1).strip():
                errors.append("provenance header missing %s" % field)

    by_num = {s["number"]: s for s in numbered}

    if 1 in by_num:
        if len(paragraphs(by_num[1]["lines"])) != 1:
            errors.append("section 1 must be one paragraph")

    if 3 in by_num:
        paras = paragraphs(by_num[3]["lines"])
        if not paras:
            errors.append("section 3 is empty")
        elif len(paras) > 10:
            errors.append("section 3 has more than 10 lessons")
        else:
            for index, para in enumerate(paras, 1):
                if not BOLD_TITLE.match(para):
                    errors.append("lesson %d lacks a bold title followed by prose" % index)
    elif lessons_supplied > 0:
        errors.append("section 3 is missing but %d lessons were supplied" % lessons_supplied)

    if 4 in by_num:
        blocks = paragraphs(by_num[4]["lines"])
        if not blocks:
            errors.append("section 4 is empty")
        for index, block in enumerate(blocks, 1):
            low = block.lower()
            m = re.search(r"state\s*\**\s*:\s*\**\s*([^.;|\n]+)", low)
            if not m:
                errors.append("contrast block %d missing state" % index)
            elif not any(m.group(1).strip().startswith(s) for s in STATES):
                errors.append("contrast block %d has an invalid state" % index)
            if "evidence" not in low:
                errors.append("contrast block %d missing evidence" % index)
            if "note" not in low:
                errors.append("contrast block %d missing note" % index)
    else:
        if not any(s["title"] == "No contrast note" for s in sections):
            errors.append("section 4 is missing without the contrast omission note")

    if 5 in by_num:
        rows = [l.strip() for l in by_num[5]["lines"] if l.strip().startswith("|")]
        if len(rows) < 3:
            errors.append("section 5 lacks a two-column POSITIVE vs NEGATIVE table")
        else:
            header = [c.strip() for c in rows[0].strip("|").split("|")]
            if len(header) != 2 or header[0].upper() != "POSITIVE" or header[1].upper() != "NEGATIVE":
                errors.append("section 5 table is not two columns POSITIVE vs NEGATIVE")
            for row in rows:
                if len(row.strip("|").split("|")) != 2:
                    errors.append("section 5 table row does not have two columns")
                    break

    for num in (6, 7):
        if num in by_num and not [l for l in by_num[num]["lines"] if l.strip()]:
            errors.append("section %d carries no rule" % num)

    return errors[:1]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate a Past Year Review report structure.")
    parser.add_argument("report", type=Path)
    parser.add_argument("--lessons", type=int, default=0)
    args = parser.parse_args(argv)
    try:
        text = args.report.read_text(encoding="utf-8")
    except OSError as exc:
        sys.stderr.write("ERROR: cannot read report: %s\n" % exc)
        return 1
    errors = validate(text, args.lessons)
    if errors:
        sys.stderr.write("ERROR: %s\n" % errors[0])
        return 1
    sys.stdout.write("PASS\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
