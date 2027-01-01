# Annual plan interview blocks

These are the eight blocks `plan-interview` walks when `horizon=annual-plan`. Eight blocks in fixed order. One block per turn, one checkpoint write after each completed block. A block is skipped only when the human says so.

## 1. Target year

- Which year are we planning?
- Which date does the plan start and which date does it close?

## 2. Life areas

- Which areas of your life does this year touch: work, health, family, money, learning, other?
- Which of those areas do you want to change this year, and which do you want to keep as they are?

## 3. Current position

- Where do you stand today in each area you named?
- What did you finish, drop or leave open in the last twelve months?

## 4. Constraints

- What time or budget can you actually spend each week?
- What is fixed and cannot move: work schedule, family duties, health limits, deadlines?
- What did you learn from last year's plan about what does not work for you?

## 5. Candidate objectives

- What do you want to be true at the end of the year in each area?
- Which of those would you still want if the others failed?
- What would a year without progress on them look like?

## 6. Candidate sub-objectives

- For each candidate objective, what would a concrete step look like that you could start within a month?
- Which of those steps depend on something outside your control?

## 7. Risks

- What could stop each objective: time, energy, money, other people, motivation?
- What has stopped you before on the same objective?
- What would you do when that risk shows up?

## 8. Desired feeling

- How do you want to feel at the end of the year looking back at it?
- Which one sentence would you want to read in next year's review?

## Checkpoint write

After each completed block the skill appends the answers to the checkpoint file at the confirmed path and rewrites `last_completed_block` with that block index. A block the human skipped is recorded as `skipped` with its index and never blocks the next one.

## Fast path

The fast path accepts one pasted year summary instead of the eight blocks. It starts only after the human answers an explicit confirmation that names the lost granularity: without the block answers the goal card and the pre-mortem rely on the summary alone.

- Confirmed: take the pasted summary, record `source: summary` in the checkpoint with the summary text as the single answer, and return it as the interview material.
- Declined, ignored or unanswered: start the block interview at block 1.
- The checkpoint rule is unchanged: one write after the fast-path step completes, at the confirmed path.
