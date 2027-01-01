# Quarter Review - report template

## Provenance

- **Quarter**: the confirmed quarter of the review.
- **Language**: the report language chosen at runtime.
- **Sources**: kind and pointer for every source used.
- **Approved 20%**: the approved positive and negative selection, verbatim.

## 1. Quarter summary

One paragraph.

## 2. Milestones

The milestones of the quarter, in chronological order.

## 3. Lessons learned

Up to 10 paragraphs. Each lesson is one paragraph with an inline bold title followed by prose:

**Title.** Prose.

Render only the lessons confirmed at the `review-lessons` gate. When no lesson survives, omit this heading and its body.

## 4. Contrast with the plan

One block per planned objective: state (achieved, partial or not achieved), evidence and a brief note.

Render only the contrast blocks confirmed at the `review-contrast` gate. Omit this section with a short note only when there was no plan and the human declined to state one.

## 5. Positive vs Negative

| POSITIVE | NEGATIVE |
| --- | --- |
| an item from the approved positive selection | an item from the approved negative selection |

## 6. Schedule once a month

The text rules derived from the approved positives. Text only: no calendar event and no `.ics`.

## 7. Things to avoid

The text rules derived from the approved negatives. Text only: no calendar event and no `.ics`.

## Appendix (optional)

The sources appendix, only when the human wants one: kind, title and pointer for every source used.
