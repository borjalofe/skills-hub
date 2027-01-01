#!/usr/bin/env python3
"""Deterministic structure validator for an annual plan report.

Invocation: python3 validate_annual_report.py <report.md>

Exit 2 with the usage line when the argument count is wrong, or with one
line "ERROR: <reason>" on stderr when the report path cannot be read or
decoded.

Exit 0 with no output when the report satisfies the plan-report
template for the annual horizon:
an objectives section holding 1 to 5 objectives, each with a title, an
SMART subsection, a goal card with its four fields and a pre-mortem with
at least one risk entry, and 1 to 4 sub-objectives per objective with the
same shape; an optional sources section whose entries carry only title,
kind and URI, with no missing field and no free text beside the entries;
and no section outside the template.

Exit 1 with one line "ERROR: <reason>" on stderr when the report breaks a
rule: a missing objectives section, a duplicated template section,
content before the first objective, an objective or sub-objective
out of the template shape, and a section outside the template. The
validator never writes to any file.
"""

import re
import sys

TEMPLATE_SECTIONS = (
    ("Objectives", re.compile(r"^##\s+(?:\d+\.\s*)?Objectives\s*$", re.IGNORECASE)),
    ("Sources", re.compile(r"^##\s+(?:\d+\.\s*)?Sources\s*$", re.IGNORECASE)),
)
OBJECTIVES_RE = TEMPLATE_SECTIONS[0][1]
SOURCES_RE = TEMPLATE_SECTIONS[1][1]
LEVEL3_RE = re.compile(r"^###\s+(.*)$")
LEVEL4_RE = re.compile(r"^####\s+(.*)$")
NUMBERED_RE = re.compile(r"^\d+(?:\.\d+)*\.?\s*(.*)$")
SUB_OBJECTIVE_RE = re.compile(r"^\d+\.\d+\.\d+\.?\s*(.*)$")
FIELD_RE = re.compile(r"^-\s+\*\*([^*]+)\*\*\s*:\s*(.*)$")

GOAL_CARD_FIELDS = [
    "ambitious goal",
    "difficulty",
    "why",
    "feeling hoped for on completion",
]
SUBSECTIONS = {"smart": "SMART", "goal card": "goal card", "pre-mortem": "pre-mortem"}
SOURCE_FIELDS = {"title", "kind", "uri"}
SOURCE_LABELS = (("title", "Title"), ("kind", "Kind"), ("uri", "URI"))


def _split_sections(lines):
    """Group report lines under their level-2 headings.

    Every stored pair is (line_index, line), where line_index is the
    zero-based absolute line number of that line in the whole report text,
    not a position relative to its section.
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


def _title_from_heading(text):
    stripped = text.strip()
    match = NUMBERED_RE.match(stripped)
    if match:
        return match.group(1).strip()
    return stripped


def classify_level4_heading(heading):
    """Say what a level-4 heading means in the template.

    A numbered shape like "1.1.1 Short title" is a sub-objective. A named
    heading is a subsection when it is SMART, Goal card or Pre-mortem. Any
    other heading is unknown and breaks the template.
    """
    heading = heading.strip()
    sub_match = SUB_OBJECTIVE_RE.match(heading)
    if sub_match:
        return "sub-objective", sub_match.group(1).strip()
    key = heading.lower().rstrip(".")
    if key in SUBSECTIONS:
        return "subsection", key
    return "unknown", heading


def _analyze_actor(actor, kind):
    """Check one objective or sub-objective for its required parts."""
    if not actor["title"]:
        return "%s is missing its title" % kind
    for key, label in SUBSECTIONS.items():
        if key not in actor["parts"]:
            return "%s is missing a %s subsection" % (kind, label)
        if not any(line.strip() for _, line in actor["parts"][key]):
            return "%s has an empty %s subsection" % (kind, label)

    card_fields = set()
    for _, line in actor["parts"]["goal card"]:
        match = FIELD_RE.match(line.strip())
        if match:
            card_fields.add(match.group(1).strip().lower())
    for field in GOAL_CARD_FIELDS:
        if field not in card_fields:
            return "goal card is missing field: %s" % field

    risks = [
        line
        for _, line in actor["parts"]["pre-mortem"]
        if line.strip().startswith("- ")
    ]
    if not risks:
        return "pre-mortem has no risk entry"
    return None


def validate(text):
    """Return the first rule the report breaks, or None when it is valid."""
    lines = text.splitlines()
    sections = _split_sections(lines)

    for section in sections:
        heading = section["heading"]
        if not any(pattern.match(heading) for _, pattern in TEMPLATE_SECTIONS):
            return "section outside template: %s" % heading[3:].strip()

    for name, pattern in TEMPLATE_SECTIONS:
        matches = [s for s in sections if pattern.match(s["heading"])]
        if len(matches) > 1:
            return "duplicate section: %s" % name

    objectives_section = next(
        (s for s in sections if OBJECTIVES_RE.match(s["heading"])), None
    )
    if objectives_section is None:
        return "objectives section is missing"

    objectives = []
    current_objective = None
    current_sub = None
    current_actor = None
    current_part = None

    for line_index, line in objectives_section["lines"]:
        level4 = LEVEL4_RE.match(line)
        level3 = LEVEL3_RE.match(line) if not level4 else None

        if (
            current_objective is None
            and line.strip()
            and not level3
            and not level4
        ):
            return "unexpected content before the first objective"

        if level3:
            current_objective = {
                "title": _title_from_heading(level3.group(1)),
                "parts": {},
                "subs": [],
            }
            objectives.append(current_objective)
            current_sub = None
            current_actor = current_objective
            current_part = None
            continue

        if level4:
            heading = level4.group(1).strip()
            kind, value = classify_level4_heading(heading)
            if kind == "sub-objective":
                if current_objective is None:
                    return "sub-objective outside an objective: %s" % heading
                current_sub = {
                    "title": value,
                    "parts": {},
                }
                current_objective["subs"].append(current_sub)
                current_actor = current_sub
                current_part = None
                continue
            if kind == "subsection":
                if current_actor is None:
                    return "subsection outside an objective: %s" % heading
                current_part = value
                current_actor["parts"][value] = []
                continue
            return "section outside template: %s" % heading

        if current_actor is not None and current_part is not None:
            # line_index is the zero-based absolute report line.
            current_actor["parts"][current_part].append((line_index, line))

    if not objectives:
        return "objectives count out of bounds: 0"
    if len(objectives) > 5:
        return "objectives count out of bounds: %d" % len(objectives)

    for objective in objectives:
        error = _analyze_actor(objective, "objective")
        if error:
            return error
        if not objective["subs"]:
            return "objective has no sub-objectives"
        if len(objective["subs"]) > 4:
            return "objective has more than 4 sub-objectives: %d" % len(
                objective["subs"]
            )
        for sub in objective["subs"]:
            error = _analyze_actor(sub, "sub-objective")
            if error:
                return error

    sources_section = next(
        (s for s in sections if SOURCES_RE.match(s["heading"])), None
    )
    if sources_section is not None:
        entries = []
        current_entry = None
        for _, line in sources_section["lines"]:
            stripped = line.strip()
            if not stripped:
                continue
            match = FIELD_RE.match(stripped)
            if not match:
                return "unexpected content in sources"
            field = match.group(1).strip()
            key = field.lower()
            if key not in SOURCE_FIELDS:
                return "source entry has unexpected field: %s" % field
            if key == "title":
                current_entry = {}
                entries.append(current_entry)
            elif current_entry is None:
                return "source entry is missing field: Title"
            current_entry[key] = True
        for entry in entries:
            for key, label in SOURCE_LABELS:
                if key not in entry:
                    return "source entry is missing field: %s" % label

    return None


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
    error = validate(text)
    if error is not None:
        print("ERROR: %s" % error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
