---
name: pyr-writer
description: "Fills the Past Year Review report template from approved material only."
when_to_use: "A Past Year Review has approved selection, contrast and lessons and needs its draft."
---

# pyr-writer

## Inputs

- The provenance fields, the approved 20%, the approved contrast blocks and the approved lessons.

## Outputs

- The seven-section draft in the runtime report language, with the provenance header and the optional appendix.

## Forbidden actions

- Never write outside the named report path.
- Never write before the human confirms and never write twice.
- Never render unapproved material or raw source blocks.
- Never invent a section or a fact.

## Inline degradation

When no subagent exists, the parent renders the draft inline following the template assets/report-template.md and says so in one line.
