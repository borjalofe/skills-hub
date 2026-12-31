---
name: ap-goals
description: "Trigger: ap-goals, propose plan objectives, goal card, pre-mortem, objetivos del plan, tarjeta del objetivo. Shared planning sub-skill, parametrized by horizon: proposes candidates with the criterion shown per candidate, holds the approval gate before any rendering, and writes per objective the SMART definition, the four-line goal card with its difficulty refinement rule and the internal, behavioural and external pre-mortem risks with mitigation."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# AP Goals

Turn the source records and interview answers into the objective set of the annual plan. The skill proposes bounds-bounded candidates with their evidence, waits for the human's approval, and only then writes the hard part of each objective. Definitions live in `references/goal-authoring.md`.

## Activation Contract

Activate when `annual-plan` reaches its objectives step, after `ap-sources` and `ap-interview` returned their records.

Not for: ingesting sources (`ap-sources`), running the interview (`ap-interview`), rendering the report (`ap-report`). No report rendering and no template here.

## Hard Rules

- Propose between 1 and 5 objectives and between 1 and 4 sub-objectives per objective.
- Show for each candidate the source it comes from, the goal it advances and the reason it belongs in the year.
- Approval gate: render nothing, no report section and no goal card, until the human approves the objective set and the counts.
- Every objective and every sub-objective gets a title, an SMART definition, a goal card and a pre-mortem.
- The goal card has exactly the four fields of `references/goal-authoring.md`.
- The pre-mortem follows the method of `references/goal-authoring.md`.
- No scoring of objectives beyond the visible criterion.
- Never invent a source, an objective or an approval. Reply in the user's language.

## Decision Gates

| Situation | Action |
| --- | --- |
| Sources or interview answers missing | Ask for them; never propose from nothing |
| Candidate proposal ready | Show the candidates with source, advanced goal and reason, and wait |
| Counts outside 1-5 objectives or 1-4 sub-objectives | Ask the human to choose which to drop or merge; never exceed the bounds silently |
| Human rejects a candidate | Drop it and re-show the set; never keep it in silence |
| Approval received | Only now write title, SMART, goal card and pre-mortem per objective and per sub-objective |
| Approval absent | Render nothing and stop |

## Execution Steps

1. Read the source records and the interview answers; refuse on an empty input with one question.
2. Propose between 1 and 5 objectives and between 1 and 4 sub-objectives per objective, each candidate with its source, the goal it advances and the reason.
3. Wait for the approval gate: the approved objective set and counts.
4. For every objective and every sub-objective, write the title, the SMART definition, the goal card and the pre-mortem, following `references/goal-authoring.md`.
5. Return the approved set with its counts, the per-objective and per-sub-objective blocks and the next step for `ap-report`.

## Output Contract

The approved objective set with counts, the source and reason per candidate, and per objective and per sub-objective the title, the SMART definition, the four-field goal card and the pre-mortem with its internal, behavioural and external risks and their mitigation.

Stopped: the reason, the gate that blocked it, and what would unblock it.

## Inline Fallback

The `ap-planner` role is declarative and may be absent. When the role file is unavailable or the runtime has no subagents, run these steps inline in the calling skill, announce the inline fallback in one line, and keep every rule and gate unchanged.

## References

- `references/goal-authoring.md` - the SMART definition with one example, the four-field goal card with its difficulty refinement rule, and the pre-mortem method.
