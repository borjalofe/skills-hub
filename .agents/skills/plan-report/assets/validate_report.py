#!/usr/bin/env python3
"""Deterministic structure validator for a quarter plan report.

Invocation: python3 validate_report.py <report.md>

Usage and exit codes:

- Exit 0 with no output when the report satisfies the plan-report
  template for the quarter horizon: a title "# Quarter plan <YYYY> Q<n>",
  the template sections in order with no section outside the template and
  no section repeated, 1 to 5 objectives each with its title, its SMART
  line and its criterion, a goal card with the four fields and a
  difficulty of easy, hard or impossible, a pre-mortem with the three risk
  classes and their mitigation; one weekly action per complete ISO week
  of the target quarter, in chronological order, each labelled with its
  ISO week number and Monday-to-Sunday range computed with
  datetime.date.isocalendar, and each with its title and SMART line; a
  sources section holding only kind, title and URI entries whenever a
  source was used; and at most one pasted block, inside the verbatim
  block section, flagged with its source URI.

- Exit 1 with one line "ERROR: <violation>" on stderr per violation, in
  report order, when the report breaks one or more rules. Every violation
  found is listed, not only the first one.

- Exit 2 with the usage line on stderr when the argument count is wrong,
  or with one "ERROR: <reason>" line on stderr when the report path
  cannot be read or decoded.

The validator only reads the report; it never writes to any file.
"""

import datetime
import re
import sys

TITLE_RE = re.compile(r"^#\s+Quarter plan\s+(\d{4})\s+Q([1-4])\s*$")
SECTION_PATTERNS = (
    ("Objectives", re.compile(r"^##\s+1\.\s*Objectives\s*$")),
    ("Weekly actions", re.compile(r"^##\s+2\.\s*Weekly actions\s*$")),
    ("Sources", re.compile(r"^##\s+3\.\s*Sources\s*$")),
    ("Verbatim block", re.compile(r"^##\s+4\.\s*Verbatim block\s*$")),
)
OBJECTIVE_RE = re.compile(r"^###\s+1\.(\d+)\s+(\S.*?)\s*$")
WEEK_RE = re.compile(
    r"^###\s+ISO week\s+(\d+)\s+\((\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2})\)\s*$"
)
FIELD_RE = re.compile(r"^-\s+\*\*([^*]+)\*\*\s*:\s*(.*?)\s*$")
SOURCE_URI_RE = re.compile(r"^Source URI:\s*(\S.*?)\s*$")

OBJECTIVE_FIELDS = ("Title", "SMART")
GOAL_CARD_FIELDS = (
    "Ambitious objective",
    "Difficulty",
    "Why",
    "Expected emotion",
)
DIFFICULTIES = ("easy", "hard", "impossible")
PRE_MORTEM_FIELDS = (
    "Internal risks and mitigation",
    "Behavioural risks and mitigation",
    "External risks and mitigation",
)
SOURCE_FIELDS = {"kind": "Kind", "title": "Title", "uri": "URI"}
SOURCE_KINDS = ("annual plan", "previous quarter review", "own notes", "other")


def complete_iso_weeks(year, quarter):
    """Return the complete ISO weeks of the quarter as (number, monday, sunday).

    A week is complete when its Monday and its Sunday both lie inside the
    quarter, so the partial weeks at either edge are left out.
    """
    first_month = 3 * (quarter - 1) + 1
    start = datetime.date(year, first_month, 1)
    last_month = first_month + 2
    if last_month == 12:
        end = datetime.date(year, 12, 31)
    else:
        end = datetime.date(year, last_month + 1, 1) - datetime.timedelta(days=1)

    weeks = []
    day = start
    while day <= end:
        if day.weekday() == 0:
            sunday = day + datetime.timedelta(days=6)
            if sunday <= end:
                weeks.append((day.isocalendar()[1], day, sunday))
        day += datetime.timedelta(days=1)
    return weeks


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


def _field(line):
    match = FIELD_RE.match(line.strip())
    if not match:
        return None, None
    return match.group(1).strip(), match.group(2).strip()


def _check_objectives(section, violations):
    objectives = []
    current = None
    block = "header"
    for _, line in section["lines"]:
        heading = re.match(r"^####\s+(.*?)\s*$", line)
        if heading:
            name = heading.group(1).strip().lower()
            if name in ("goal card", "pre-mortem"):
                block = name
                if current is None:
                    violations.append(
                        "subsection outside an objective: %s" % heading.group(1).strip()
                    )
                else:
                    current["blocks"][name] = []
                continue
            violations.append("section outside template: %s" % heading.group(1).strip())
            continue
        objective = OBJECTIVE_RE.match(line)
        if objective:
            current = {
                "number": objective.group(1),
                "title": objective.group(2),
                "blocks": {"header": [], "goal card": [], "pre-mortem": []},
            }
            objectives.append(current)
            block = "header"
            continue
        if current is None:
            if line.strip():
                violations.append("unexpected content before the first objective")
            continue
        current["blocks"][block].append(line)

    if not objectives:
        violations.append("objectives count out of bounds: 0")
    elif len(objectives) > 5:
        violations.append("objectives count out of bounds: %d" % len(objectives))

    for position, objective in enumerate(objectives, start=1):
        label = "1.%s" % objective["number"]
        if int(objective["number"]) != position:
            violations.append(
                "objective heading out of order: %s at position %d" % (label, position)
            )

        header = {}
        for line in objective["blocks"]["header"]:
            name, value = _field(line)
            if name is None:
                if line.strip():
                    violations.append(
                        "objective %s has unexpected content: %s" % (label, line.strip())
                    )
                continue
            header[name] = value
        for name in OBJECTIVE_FIELDS:
            if name not in header:
                violations.append("objective %s is missing its %s line" % (label, name))
            elif not header[name]:
                violations.append("objective %s has an empty %s line" % (label, name))

        card = {}
        for line in objective["blocks"]["goal card"]:
            name, value = _field(line)
            if name is None:
                if line.strip():
                    violations.append(
                        "goal card of objective %s has unexpected content: %s"
                        % (label, line.strip())
                    )
                continue
            if name not in GOAL_CARD_FIELDS:
                violations.append(
                    "goal card of objective %s has an unexpected field: %s" % (label, name)
                )
                continue
            card[name] = value
        for name in GOAL_CARD_FIELDS:
            if name not in card:
                violations.append(
                    "goal card of objective %s is missing field: %s" % (label, name)
                )
            elif not card[name]:
                violations.append(
                    "goal card of objective %s has an empty field: %s" % (label, name)
                )
        difficulty = card.get("Difficulty", "").rstrip(". ").lower()
        if difficulty and difficulty not in DIFFICULTIES:
            violations.append(
                "goal card of objective %s has an unknown difficulty: %s"
                % (label, card.get("Difficulty", ""))
            )

        risks = {}
        for line in objective["blocks"]["pre-mortem"]:
            name, value = _field(line)
            if name is None:
                continue
            risks[name] = value
        for name in PRE_MORTEM_FIELDS:
            if name not in risks:
                violations.append(
                    "pre-mortem of objective %s is missing: %s" % (label, name)
                )
            elif not risks[name]:
                violations.append(
                    "pre-mortem of objective %s has an empty line: %s" % (label, name)
                )
    return objectives


def _check_weekly_actions(section, weeks, violations):
    actions = []
    for _, line in section["lines"]:
        if not line.strip():
            continue
        match = WEEK_RE.match(line)
        if match:
            number = match.group(1)
            try:
                start = datetime.date.fromisoformat(match.group(2))
                end = datetime.date.fromisoformat(match.group(3))
            except ValueError:
                violations.append("weekly action has an invalid date range: %s" % line.strip())
                continue
            actions.append(
                {
                    "label": line.strip(),
                    "number": int(number),
                    "start": start,
                    "end": end,
                    "title": None,
                    "smart": None,
                }
            )
            continue
        if line.startswith("### "):
            violations.append(
                "weekly action heading is not an ISO week label: %s" % line[4:].strip()
            )
            continue
        if not actions:
            violations.append("unexpected content before the first weekly action")
            continue
        name, value = _field(line)
        if name == "Title":
            actions[-1]["title"] = value
        elif name == "SMART":
            actions[-1]["smart"] = value
        else:
            violations.append(
                "weekly action ISO week %d has unexpected content: %s"
                % (actions[-1]["number"], line.strip())
            )

    if weeks is not None:
        if len(actions) != len(weeks):
            violations.append(
                "weekly action count is %d, expected %d complete ISO weeks"
                % (len(actions), len(weeks))
            )
        for position, action in enumerate(actions):
            if position >= len(weeks):
                break
            number, monday, sunday = weeks[position]
            if (
                action["number"] != number
                or action["start"] != monday
                or action["end"] != sunday
            ):
                violations.append(
                    "weekly action %d is ISO week %d (%s to %s), expected ISO week %d (%s to %s)"
                    % (
                        position + 1,
                        action["number"],
                        action["start"].isoformat(),
                        action["end"].isoformat(),
                        number,
                        monday.isoformat(),
                        sunday.isoformat(),
                    )
                )

    for action in actions:
        label = "ISO week %d" % action["number"]
        if not action["title"]:
            violations.append("weekly action %s is missing its Title line" % label)
        if not action["smart"]:
            violations.append("weekly action %s is missing its SMART line" % label)
    return actions


def _check_sources(section, violations):
    entries = []
    current = None
    for _, line in section["lines"]:
        if not line.strip():
            continue
        name, value = _field(line)
        if name is None:
            violations.append("unexpected content in sources: %s" % line.strip())
            continue
        key = name.lower()
        if key not in SOURCE_FIELDS:
            violations.append("source entry has an unexpected field: %s" % name)
            continue
        if key == "kind":
            current = {"Kind": value}
            entries.append(current)
            if value.lower() not in SOURCE_KINDS:
                violations.append("source entry has an unknown kind: %s" % value)
            continue
        if current is None:
            violations.append("source entry is missing field: Kind")
            continue
        current[SOURCE_FIELDS[key]] = value
    if not entries:
        violations.append("sources section has no entry")
    for position, entry in enumerate(entries, start=1):
        for label in ("Kind", "Title", "URI"):
            if not entry.get(label):
                violations.append(
                    "source entry %d is missing field: %s" % (position, label)
                )
    return entries


def _check_verbatim(section, violations):
    items = [
        (offset, line.strip())
        for offset, (_, line) in enumerate(section["lines"])
        if line.strip()
    ]
    quote_offsets = [offset for offset, text in items if text.startswith(">")]
    runs = 0
    previous = None
    for offset in quote_offsets:
        if previous is None or offset != previous + 1:
            runs += 1
        previous = offset
    if runs > 1:
        violations.append("more than one pasted block in the verbatim block section")

    source_uri = None
    for offset, text in items:
        match = SOURCE_URI_RE.match(text)
        if not match:
            continue
        if not quote_offsets or offset < quote_offsets[-1]:
            violations.append("verbatim block has a misplaced Source URI line")
        elif source_uri is not None:
            violations.append("verbatim block has more than one Source URI line")
        else:
            source_uri = match.group(1)
    if quote_offsets and source_uri is None:
        violations.append("verbatim block is missing its Source URI line")

    for _, text in items:
        if text.startswith(">") or SOURCE_URI_RE.match(text):
            continue
        violations.append("unexpected content in the verbatim block section: %s" % text)
    return source_uri


def validate(text):
    """Return the list of rule violations in the report, empty when valid."""
    lines = text.splitlines()
    violations = []

    title = next((line for line in lines if line.strip()), "")
    match = TITLE_RE.match(title)
    weeks = None
    if not match:
        violations.append("title must read '# Quarter plan <YYYY> Q<1-4>': %s" % title.strip())
    else:
        weeks = complete_iso_weeks(int(match.group(1)), int(match.group(2)))

    sections = _split_sections(lines)
    known = []
    for section in sections:
        heading = section["heading"]
        found = [name for name, pattern in SECTION_PATTERNS if pattern.match(heading)]
        if not found:
            violations.append("section outside template: %s" % heading[3:].strip())
            continue
        known.append(found[0])
    for name in set(known):
        if known.count(name) > 1:
            violations.append("duplicate section: %s" % name)
    order = [name for name, _ in SECTION_PATTERNS if name in known]
    if [name for name in known if name in order] != order:
        violations.append("sections are out of template order")

    first_section_index = min(
        (index for index, line in enumerate(lines) if line.startswith("## ")), default=len(lines)
    )
    for line in lines[1:first_section_index]:
        if line.strip():
            violations.append("unexpected content outside the report sections: %s" % line.strip())

    by_name = {}
    for section in sections:
        for name, pattern in SECTION_PATTERNS:
            if pattern.match(section["heading"]):
                by_name.setdefault(name, section)

    for name in ("Objectives", "Weekly actions"):
        if name not in by_name:
            violations.append("%s section is missing" % name.lower())

    if "Objectives" in by_name:
        _check_objectives(by_name["Objectives"], violations)
    if "Weekly actions" in by_name:
        _check_weekly_actions(by_name["Weekly actions"], weeks, violations)

    source_uri = None
    if "Verbatim block" in by_name:
        source_uri = _check_verbatim(by_name["Verbatim block"], violations)

    for section in sections:
        if section is by_name.get("Verbatim block"):
            continue
        for _, line in section["lines"]:
            if line.strip().startswith(">"):
                violations.append(
                    "pasted block outside the verbatim block section: %s" % line.strip()
                )
            if SOURCE_URI_RE.match(line.strip()):
                violations.append("Source URI line outside the verbatim block section")

    if "Sources" in by_name:
        _check_sources(by_name["Sources"], violations)
    elif source_uri is not None:
        violations.append("sources section is missing while the report pastes a source block")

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
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
