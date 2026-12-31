# Past Year Review report contract

## Provenance header

Required in every report:

- review window,
- report language,
- sources used, with kind and pointer,
- the approved 20% selection.

## Sections

The report carries seven sections in order: 1. Year summary, 2. Milestones, 3. Lessons learned, 4. Contrast with the annual plan, 5. Positive vs Negative, 6. Schedule once a month, 7. Things to avoid, plus the optional appendix.

- Section 3 renders up to 10 lessons, each as one paragraph with an inline bold title and prose, and is omitted, heading and body, when no lesson survives.
- Lessons come only from the approved `review-lessons` gate; nothing else is rendered there.
- Section 4 renders contrast blocks only from the approved `review-contrast` gate, and is omitted with a short note only when there was no plan and the human declined to state one.
- Sections 6 and 7 are text rules only; no calendar event and no `.ics` file is produced.

## Minimization and privacy

- Third-party names are allowed.
- Verbatim raw source blocks are forbidden: summarize into facts with a pointer instead.

## Write

Ask the report path at runtime, confirm before the first write, and write only that file, once. The report language is the language chosen at runtime and is never assumed.
