# Weekly recall interview

Walk the configured review window week by week and record what the human reports in two columns. One round per week; never more than one week per round.

## Rounds

- One round per week of the configured window, in chronological order.
- Each round asks what happened that week and waits for the answer before the next one.
- Each round records at least one item per column when the human has one, and writes the checkpoint after the week is complete.

## Recorded item

Every recorded item names the person, activity or commitment together with the peak emotion and its sign, and the sign places it in a column:

- `POSITIVE`: the peak emotion was positive.
- `NEGATIVE`: the peak emotion was negative.

| Column | Item | Peak emotion | Sign |
| --- | --- | --- | --- |
| POSITIVE | the named person, activity or commitment | the peak emotion felt | positive |
| NEGATIVE | the named person, activity or commitment | the peak emotion felt | negative |

An item with no named person, activity or commitment, or with no peak emotion, is not recorded: ask for the missing part.

## Fast path

A pasted year summary replaces the weekly walk, and it runs only after an explicit confirmation that states the loss of weekly granularity:

1. Explain in one short paragraph that the fast path skips the week-by-week rounds and loses the weekly granularity: no week index, no per-week record.
2. Ask for an explicit confirmation. Anything short of a clear yes keeps the weekly walk; a refusal, a silence or a hedge stays on the weeks.
3. On the explicit yes, read the pasted summary, record the items in the two columns with the same item shape, and record the grain as `summary` instead of a week index.
4. Do not write the checkpoint on the fast path and never report a completed week index: a later resume reports the `summary` grain and does not pretend to have a completed week index.
5. A later resume of a fast-path run does not resume week by week; if the human wants weeks, the weekly walk starts at the first week of the window.

## Checkpoint

`assets/checkpoint-template.json` carries the format version, the review window and the completed week index. Write it after each completed week, in the working directory of the run, never in the repository.

## Resume contract

Validate the checkpoint before resuming:

- Version matches and the window matches the configured one: resume at the next week after `completed_week_index` and continue the rounds.
- The run was a fast-path run with grain `summary`: report that grain, never claim a completed week index, and do not resume weekly rounds.
- Version or window mismatch: ask the user before restarting; never resume silently and never discard the recorded weeks without an answer.
- No checkpoint: start at the first week of the window.
