# Match Rubric

One score, one method line, one threshold. The number is a coverage estimate for the offer as written, not a probability of getting hired.

## Decomposition

Before scoring, split the offer into three lists and quote the line that produced each item:

- `MUST` - requirements the posting states as mandatory (years, stack, language level, location, contract type).
- `NICE` - the "valuable", "plus", "bonus" list.
- `HOUSE` - what the company reveals about itself: product, stage, team shape, ways of working.

A requirement nobody can evidence goes to `MUST` and counts against the candidate. Never quietly move it to `NICE`.

## Scoring

Default weights: `MUST` 70%, `NICE` 20%, `HOUSE` relevance 10%. They are a starting heuristic, not a measurement: if you change them, report the weights you used on the method line.

For each list, score coverage from 0 to 1 using evidence:

- full: the CV or LinkedIn states it directly, with a pointer;
- partial: adjacent evidence, transferable stack, or a shorter duration than asked;
- absent: no evidence anywhere.

`Match = round(70 * must_coverage + 20 * nice_coverage + 10 * house_coverage)`.

Show the arithmetic in one line, for example:

```
Match 68% = 70*0.71 (5 of 7 must) + 20*0.50 (2 of 4 nice) + 10*0.80 (product adjacent)
```

Rules that hold regardless of the arithmetic:

- Gaps lower the score. Never invent experience to raise it, and never round up to clear a threshold.
- A hard blocker (language level, work permit, mandatory on-site, wrong seniority band) caps the score at 49 and is named as a blocker, not a gap.
- Two readings of the same fact (CV says 3 years, LinkedIn says 2) use the lower one and log the drift.

## LinkedIn corroboration

LinkedIn is not a term in the Match formula. It never adds to nor subtracts from the number; it reports how far the public profile backs the score:

- supported: the profile states the claims the CV leans on.
- silent: the CV claims it, the profile does not. Report `unsupported on LinkedIn: <claim>`. The score stands, reported as CV-only.
- contradictory: dates, titles, employers, or numbers differ. List both versions and ask which is correct before drafting. Never draft from the wrong one.
- `BLOCKED`: the profile could not be read. Report the score as CV-only.

Because the profile does not enter the arithmetic, a silent profile and a supported one can share a number; the corroboration line is what differs. Never average two contradictory versions.

## Threshold

Ask for the user's threshold if they did not state it, and suggest 50% once:

```
No threshold given. 50% is a common convention rather than a measured statistic, and your number decides.
```

The user's number governs, including a number below 50%. Two replies need a defined path:

- a number: that number is the threshold;
- no number, or a refusal to set one: apply the suggested 50% and report `threshold 50% (suggested, no value given)`. Never ask twice.

- `Match >= threshold`: proceed to the tailored pack, unless a hard blocker applies and the user has not overridden it.
- `Match < threshold`: stop. Deliver the read only, and say exactly what a change of decision would require. The explicit override path described under the noise rule applies here too.

## Noise rule

Any candidacy under 50% is noise, regardless of the threshold or an override:

```
noise: true
This application is noise (42% match, under the 50% floor).
```

The label appears in exactly three places: the Match block, the checklist, and the closing line of the delivery. It never appears inside the tailored CV or the cover letter, which are submission artifacts a recruiter reads. It is a fact about the application, not a judgment about the candidate, and the output says it once per place.

An override is the user saying they want to continue anyway. It is recorded as `squeeze-override` and it lifts the threshold stop, never the noise label.

## Worked cases

| Case | Threshold | Override | Result |
| --- | --- | --- | --- |
| 68% `70*0.71 + 20*0.50 + 10*0.80` | none given, 50% suggested, user answers 60 | no | Proceed; no noise label |
| 42% `70*0.40 + 20*0.45 + 10*0.50` | 40 | yes | Proceed with drafts, `noise: true` in the Match block, the checklist, and the closing line |
| 42% `70*0.40 + 20*0.45 + 10*0.50` | 50 | no | Stop: read only, no tailored CV, no cover letter |
| 42% | 50 | yes | Proceed with drafts, `noise: true`, and the stop recommendation restated |
| 55% | 60 | no | Stop: read only, name the two must-haves that would move it |
| 38% with language blocker | any | any | `noise: true`, blocker named, capped score explained, cap lifted only by an explicit override |

## Deal-breakers

Compare the listing against the user's stated floor for salary, remote policy, on-call, language, location, and contract type.

- Hard conflict: say it plainly, name the listing line, and let the user decide. Do not soften it into "worth a try".
- Unknown salary: state that the listing does not publish it and that the floor cannot be compared.
- Never invent a deal-breaker the user did not state, and never assume one on their behalf.
