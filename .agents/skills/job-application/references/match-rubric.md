# Match Rubric

One score, one method line, one threshold. The number is a coverage estimate for the offer as written, not a probability of getting hired.

## Decomposition

Before scoring, split the offer into three lists and quote the line that produced each item:

- `MUST` - requirements the posting states as mandatory (years, stack, language level, location, contract type).
- `NICE` - the "valuable", "plus", "bonus" list.
- `HOUSE` - what the company reveals about itself: product, stage, team shape, ways of working.

A requirement nobody can evidence goes to `MUST` and counts against the candidate. Never quietly move it to `NICE`.

## Scoring

weight: `MUST` 70%, `NICE` 20%, `HOUSE` relevance 10%.

For each list, score coverage from 0 to 1 using evidence:

- full: the CV or LinkedIn states it directly, with a pointer;
- partial: adjacent evidence, transferable stack, or a shorter duration than asked;
- absent: no evidence anywhere.

`Match = round(70 * must_coverage + 20 * nice_coverage + 10 * house_coverage)`.

Show the arithmetic in one line, for example:

```
Match 62% = 70*0.71 (5 of 7 must) + 20*0.50 (2 of 4 nice) + 10*0.80 (product adjacent)
```

Rules that hold regardless of the arithmetic:

- Gaps lower the score. Never invent experience to raise it, and never round up to clear a threshold.
- A hard blocker (language level, work permit, mandatory on-site, wrong seniority band) caps the score at 49 and is named as a blocker, not a gap.
- Two readings of the same fact (CV says 3 years, LinkedIn says 2) use the lower one and log the drift.

## LinkedIn drift

The live profile is the public claim, so it governs the LinkedIn sub-assessment:

- CV claims X, LinkedIn supports X: no drift.
- CV claims X, LinkedIn is silent: drift, `unsupported on LinkedIn`, and the LinkedIn component scores as absent.
- CV claims X, LinkedIn states something else: drift, LinkedIn wins for the LinkedIn sub-assessment, list both versions.
- Live read blocked: mark `LinkedIn BLOCKED`, score from the CV alone, and say the score is CV-only.

Never average two contradictory versions into a middle number.

## Threshold

Ask for the user's threshold if they did not state it, and suggest 50% once:

```
No threshold given. 50% is a common floor, but your number decides.
```

The suggestion is never applied without their answer. When the user gives a number, that number governs - including a number below 50%.

- `Match >= threshold`: proceed to the tailored pack.
- `Match < threshold`: stop. Deliver the read only, and say exactly what a change of decision would require.

## Noise rule

Any candidacy under 50% is noise, regardless of the threshold or an override:

```
noise: true
This application is noise (42% match, under the 50% floor).
```

The label appears in the Match block, in the checklist, and in the closing summary. It is a fact about the application, not a judgment about the candidate, and the output says so once.

## Worked cases

| Case | Threshold | Override | Result |
| --- | --- | --- | --- |
| 62% | none given, 50% suggested, user answers 60 | no | Proceed; no noise label |
| 42% | 40 | yes | Proceed with drafts, `noise: true` in every section |
| 42% | 50 | no | Stop: read only, no tailored CV, no cover letter |
| 42% | 50 | yes | Proceed with drafts, `noise: true`, and the stop recommendation restated |
| 55% | 60 | no | Stop: read only, name the two must-haves that would move it |
| 38% with language blocker | any | any | `noise: true`, blocker named, capped score explained |

## Deal-breakers

Compare the listing against the user's stated floor for salary, remote policy, on-call, language, location, and contract type.

- Hard conflict: say it plainly, name the listing line, and let the user decide. Do not soften it into "worth a try".
- Unknown salary: state that the listing does not publish it and that the floor cannot be compared.
- Never invent a deal-breaker the user did not state, and never assume one on their behalf.
