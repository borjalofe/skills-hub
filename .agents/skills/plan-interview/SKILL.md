---
name: plan-interview
description: "Trigger: plan-interview, plan interview, entrevista del plan, block interview with checkpoint, vía rápida del plan, fast path plan. Shared planning sub-skill, parametrized by horizon: runs short blocks with a checkpoint after each block, resumes only when version, horizon, target period and last completed block all match, and offers the fast path only after an explicit lost-granularity confirmation."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# Plan Interview

Get the material out of the user's head in short blocks, one checkpoint per block, so a paused interview resumes instead of restarting. The same rules serve every horizon.

## Activation Contract

Activate when a planning flow of the family reaches its interview step and the user has material to dictate in blocks, or when a paused interview is resumed. Called by `annual-plan` and `quarter-plan`.

Not for: proposing objectives (`plan-goals`), rendering a report (`plan-report`), or reading sources (`plan-sources`).

## Horizon Parameter

- `horizon` is required. Accepted values: `annual-plan`, `quarter-plan`, `quarter-review`. If it is missing or outside the list, ask once.
- For `horizon=quarter-review`, a block is one of the 13 complete ISO weeks of the calendar quarter. The checkpoint records `horizon=quarter-review`, the quarter and the last completed week.
- For `horizon=annual-plan`, the blocks are the eight named annual blocks of `references/annual-interview-blocks.md`, in order: target year, life areas, current position, constraints, candidate objectives, candidate sub-objectives, risks and desired feeling.
- Every other horizon keeps the same block-and-checkpoint rule with its own block unit.

## Hard Rules

- One short block per turn, never a questionnaire. The block size stays small enough to answer in one message.
- A checkpoint is written after each completed block.
- The checkpoint file records version, horizon, target period and last completed block.
- Resume validates all four fields and refuses on any mismatch: never continue an interview on another horizon, another period or another version.
- The fast path is offered only after explaining the lost granularity and receiving an explicit confirmation. Without that confirmation there is no fast path.
- Never invent an answer, a block or a period. A skipped block is recorded as skipped.
- No objective proposal and no report rendering here.
- Reply in the user's language.

## Decision Gates

| Situation | Action |
| --- | --- |
| `horizon` missing or unknown | Ask once; never guess |
| Target period missing | Ask for it before the first block |
| Checkpoint file present on start | Validate version, horizon, target period and last completed block |
| Any of the four fields mismatches | Refuse to resume; state the mismatch and ask how to proceed |
| Checkpoint matches | Resume at the block after the last completed one |
| `horizon=annual-plan` and the checkpoint path is not confirmed | Ask for the path and wait for the confirmation; never write anywhere else |
| User asks for the fast path | Explain the lost granularity, wait for explicit confirmation |
| Fast path confirmed | Run it and record the confirmation; keep unconfirmed blocks as skipped |
| User skips a block | Record it as skipped and continue |
| Checkpoint cannot be written | Stop and say so; never continue without the checkpoint |

## Execution Steps

1. Resolve `horizon` and the target period. If either is missing, ask once and stop.
2. On start, look for a checkpoint. Validate version, horizon, target period and last completed block; refuse on any mismatch.
3. With a valid checkpoint, resume at the next block. Otherwise start at the first block.
4. For `horizon=quarter-review`, walk the 13 complete ISO weeks of the calendar quarter, one week per block.
5. For `horizon=annual-plan`, walk the eight blocks of `references/annual-interview-blocks.md` in order, one block per turn, and keep the annual candidate sub-objectives block in the walk.
6. After each completed block, write the checkpoint with version, horizon, target period and last completed block.
7. Offer the fast path only after explaining the lost granularity; run it only on explicit confirmation.
8. Return the collected blocks, the skipped ones and the checkpoint path to the calling skill.

## Checkpoint Shape

- `version`: the checkpoint format version.
- `horizon`: the resolved horizon.
- `target_period`: the year, the quarter or the ISO week range being planned.
- `last_completed_block`: the last completed block, or `none`.
- `skipped_blocks`: the blocks the user skipped.
- `source`: `blocks` after the block interview, `summary` after the fast path, so the reduced granularity travels with the plan.

## Output Contract

The collected blocks in order, the skipped blocks, the checkpoint path and the next step. Say whether the fast path ran and whether it was confirmed.

Stopped: the reason, the gate that blocked it, and what would unblock it.

## Inline Fallback

The interview role is declarative and may be absent. When it is unavailable, run these steps inline in the calling skill, announce the inline fallback in one line, and keep every rule and gate unchanged.

## References

- `references/annual-interview-blocks.md` - the eight annual blocks in order with the questions each one asks, the annual checkpoint write rule and the annual fast path.
