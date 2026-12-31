---
name: ap-report
description: "Trigger: ap-report, write the plan, plan template, render the plan, escribir el plan, informe del plan. Annual plan report sub-skill: asks the report language and the report path at runtime, renders the two-section template with each objective's title, SMART, goal card and pre-mortem plus its nested sub-objectives, includes the sources section only when a source was used, adds no section outside the template and writes the report exactly once after explicit confirmation."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# AP Report

Render the annual plan report from approved material only, in the language the human chose, at the path the human named, and write it exactly once. The report contract is `assets/report-template.md`.

## Activation Contract

Activate when `annual-plan` reaches its report step, after `ap-goals` returned the approved objective set with its per-objective and per-sub-objective blocks.

Not for: running the interview (`ap-interview`), authoring objectives (`ap-goals`), ingesting sources (`ap-sources`). No calendar event and no `.ics` file.

## Hard Rules

- Ask the report language and the report path at runtime; never assume either.
- Render only the sections of `assets/report-template.md`. No section outside the template and no free appendix is rendered.
- The objectives section holds the objective subsections and, nested under each objective, its sub-objective subsections; each objective and each sub-objective carries its title plus three subsections: SMART, goal card and pre-mortem.
- The sources section appears whenever at least one source was used and is omitted when there were none.
- The sources section lists only title, kind and URI per source and never copies a raw source block.
- The report is written once, after an explicit confirmation of the draft, at the confirmed path; no other path is written.
- Never invent content: only approved material enters the report. Reply in the user's language; the report itself is written in the chosen report language.

## Decision Gates

| Situation | Action |
| --- | --- |
| Report language missing | Ask for it; never assume the conversation language |
| Report path missing | Ask for it before rendering |
| Approved material missing | Ask for it; never render an empty report |
| No source was used | Omit the sources section and say so |
| Draft shown | Wait for the explicit confirmation before the single write |
| Confirmation absent or a change asked | Do not write; revise the draft and show it again |

## Execution Steps

1. Ask the report language and the report path, and wait for both.
2. Render the draft from the approved material following `assets/report-template.md`: the objectives section with each objective's title, SMART, goal card and pre-mortem, the sub-objective subsections nested under their objective with the same four parts, and the sources section whenever at least one source was used.
3. Show the draft and wait for the explicit confirmation.
4. Write the report exactly once at the confirmed path, in the chosen language.
5. Return the written path, the language and the sections rendered.

## Output Contract

The written report path, the report language, the sections rendered, and whether the sources section was included.

Stopped: the reason, the gate that blocked it, and what would unblock it.

## Inline Fallback

The `ap-writer` role is declarative and may be absent. When the role file is unavailable or the runtime has no subagents, run these steps inline in the calling skill, announce the inline fallback in one line, and keep every rule and gate unchanged.

## References

- `assets/report-template.md` - the report contract: the objectives section with the objective and nested sub-objective shape, and the sources section.
