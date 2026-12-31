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

## Checkpoint

`assets/checkpoint-template.json` carries the format version, the review window and the completed week index. Write it after each completed week, in the working directory of the run, never in the repository.

## Resume contract

Validate the checkpoint before resuming:

- Version matches and the window matches the configured one: resume at the next week after `completed_week_index` and continue the rounds.
- Version or window mismatch: ask the user before restarting; never resume silently and never discard the recorded weeks without an answer.
- No checkpoint: start at the first week of the window.
