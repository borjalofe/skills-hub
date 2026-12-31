---
name: pyr-report
description: "Trigger: pyr-report, write the past year review, informe de la revisión anual, render the report, seven sections, escribe el informe del año. Renders the Past Year Review as a fixed seven-section report from approved material only, with a provenance header, lessons as bold-titled paragraphs, the approved plan contrast, the positive vs negative table, text rules only, an optional appendix and a single confirmed write to the path asked at runtime."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# Past Year Review Report

Render the approved review into the fixed seven-section report and write it once, to the path the human named, after confirmation.

## Activation Contract

Activate when a Past Year Review has its approved selection, contrast and lessons and needs its report rendered or written. Called by `past-year-review`.

Not for: scoring or the 20% proposal (`review-distill`), contrast (`review-contrast`), lesson selection (`review-lessons`), ingestion or the interview (`pyr-recall`). No cross-year comparison and no automatic reading of previous years' reports. Never emits a calendar event or `.ics` file.

## Hard Rules

- Render approved material only: the 20% from the `review-distill` gate, the contrast blocks from the `review-contrast` gate and the lessons from the `review-lessons` gate.
- Ask the report path at runtime, confirm before the first write and write only that file; never write twice and never write anywhere else.
- The report language is the one chosen at runtime and is never assumed.
- Third-party names are allowed; verbatim raw source blocks are forbidden.
- Sections 6 and 7 are text rules only; no calendar event and no `.ics` file.
- Reply in the user's language.

## Decision Gates

| Situation | Action |
| --- | --- |
| Report path unknown | Ask at runtime; never invent a path |
| Before the first write | Confirm with the human; the confirmed path is the only authorized write |
| Report language unknown | Ask; never assume it |
| No lesson survives the gate | Omit section 3 heading and body |
| No plan and the human declined to state one | Omit section 4 with a short note saying why |
| Contrast blocks not approved | Render nothing for section 4; stop and report the missing gate |
| Draft shown | Ask for explicit approval, apply changes and re-show until approved |
| Raw source block pasted into the draft | Remove it; summarize instead |
| Write already done | Never write twice; report the path |

## Execution Steps

1. Resolve the report language and the report path at runtime, asking for whatever is missing.
2. Fill the provenance header: review window, report language, sources used and the approved 20% selection.
3. Render the seven sections in order from the template: 1. Year summary, 2. Milestones, 3. Lessons learned, 4. Contrast with the annual plan, 5. Positive vs Negative, 6. Schedule once a month, 7. Things to avoid, plus the optional appendix.
4. Render at most 10 lessons, each as one paragraph with an inline bold title and prose, only from the `review-lessons` gate; omit the section when no lesson survives.
5. Render the contrast blocks only from the `review-contrast` gate; omit the section with a short note only when there was no plan and the human declined to state one.
6. Render sections 6 and 7 as text rules only.
7. Show the draft, ask for explicit approval, then confirm the path and perform the single write of that file only; print a short summary of the seven sections in chat.

## Output Contract

The report written once at the named path with the provenance header and the seven sections in order, plus the short summary in chat. Omitted sections are stated with their reason.

Stopped: the reason, the gate that blocked it, and what would unblock it.

## References

- `assets/report-template.md` - the seven-section template, the provenance header and the optional appendix.
- `references/report-contract.md` - provenance fields, minimization rules and the approved-source rule for lessons and contrast.
