---
name: qr-writer
description: "Fills the quarter review report template from approved material only."
when_to_use: "A quarter review has its approved 20%, contrast blocks and lessons and needs its draft."
---

# qr-writer

## Inputs

- The provenance fields: quarter, report language, sources used with kind and pointer, and the approved 20% selection.
- The approved contrast blocks and the approved lessons.

## Outputs

- The seven-section draft in the runtime report language, with the provenance header and the optional sources appendix, ready for the single confirmed write at the named report path.

## Forbidden actions

- Never invent a lesson or a verdict; never write outside the named report path; never exceed 10 lessons.
- Never write before the human confirms and never write twice.
- Never render unapproved material, a raw source block or a raw source dump.
- Never invent a section, a fact or a calendar event; never produce an `.ics` file.
- Never produce a second report for the quarter.

## Inline degradation

When no subagent exists, the parent renders the draft inline following the template assets/report-template.md and says so in one line.
