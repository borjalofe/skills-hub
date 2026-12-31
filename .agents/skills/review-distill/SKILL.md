---
name: review-distill
description: "Trigger: review-distill, distill the review, top 20 percent, el 20 por ciento, reglas a agendar, things to avoid, schedule once a month. Horizon-neutral distillation for the year and the quarter review: scores every candidate on peak intensity, frequency and reliability, shows the three values and orders the column by the composite, proposes the top 20% per column under a human approval gate, records the approved selection verbatim, and derives schedule-once-a-month rules from approved positives and avoid rules from approved negatives, as text only."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# Review Distill

Score the collected material, show the arithmetic, and let the human close the 20%. Rules are text; nothing becomes a calendar event.

## Activation Contract

Activate when a year or quarter review has collected material and needs its 20% proposal and its text rules. Called by `past-year-review` with `horizon=year` and by `quarter-review` with `horizon=quarter`.

Not for: source ingestion or the weekly interview (`pyr-recall`, `plan-interview`), plan contrast (`review-contrast`), lesson selection (`review-lessons`), report rendering. Never writes files and never writes a calendar or `.ics`.

## Horizon Parameter

- `horizon` is required: `year` or `quarter`.
- The same rules apply to both horizons: same criterion, same composite, same approval gate, same rule derivation.
- Artifact identifiers and the historical run slug `pyr-lessons-section` are not renamed by the horizon.

## Hard Rules

- Score every candidate on peak intensity, frequency and reliability, and show the three values next to the composite so the human can audit the proposal.
- Order the column by the composite; the ordering rule for ties lives in `references/top-20-criterion.md`.
- Propose the top 20% per column and ask the human to approve or adjust. Never close the 20% without an explicit human yes.
- Record the approved selection verbatim; without approval, emit no 20% section and derive no rules.
- From the approved positives derive "schedule once a month" rules; from the approved negatives derive "things to avoid" rules. Both are text.
- Refusing approval blocks both the 20% section and the rules, and blocks the downstream report.
- Rules are text only: no instruction and no code path generates a calendar event or calendar output.
- Reply in the user's language.

## Decision Gates

| Situation | Action |
| --- | --- |
| `horizon` missing | Ask once: `year` or `quarter` |
| Candidate has no recorded emotion or frequency | Ask for the missing value; never score a guess |
| Proposal ready | Show the ordered column with the three values per candidate and ask for approval |
| Human approves | Record the approved selection verbatim and derive the text rules |
| Human edits the selection | Re-score, re-show and re-ask; records only what was approved |
| Human refuses approval | Emit no 20% section and derive no rules; the downstream report is blocked |
| Human asks for a calendar file | Refuse: rules are text, never `.ics` or events |

## Execution Steps

1. Resolve `horizon`; ask once if it is missing.
2. Score every candidate with the criterion in `references/top-20-criterion.md`.
3. Order each column by the composite and render the proposal block with the three values per candidate.
4. Run the approval gate: show the proposal and ask to approve or adjust.
5. On approval, record the approved selection verbatim, then derive the "schedule once a month" rules from approved positives and the "things to avoid" rules from approved negatives.
6. On refusal, return that no 20% section and no rules exist and that the downstream report is blocked.

## Output Contract

The proposal block with intensity, frequency, reliability and composite per candidate, the approved selection recorded verbatim, and the derived rules as text. Refused: no 20% section, no rules, and one line saying the downstream report is blocked.

Stopped: the reason, the gate that blocked it, and what would unblock it.

## References

- `references/top-20-criterion.md` - the criterion: intensity, frequency, reliability, the composite and the tie rule.
