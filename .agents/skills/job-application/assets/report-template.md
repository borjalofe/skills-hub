# Report Template

Delivery skeleton for one candidacy. Keep the section order. Mark a section `BLOCKED` or `N/A` with a reason instead of deleting it.

Fill rules:

- Evidence scheme: `[CV:R2]`, `[LI:ABOUT]`, `[U]`, `[CALC]`, `TODO`, defined in the sibling skill `cv-seniority-audit` under its `references/evidence-rules.md`. This package cites them and does not restate them.
- `UNKNOWN` marks a fact the user did not supply after being asked. `TODO` marks content still to be written. Two different tokens, never interchangeable.
- Every `TODO` and every `UNKNOWN` that blocks a decision appears again in section 10.
- Nothing here is written to disk unless section 11 records an explicit yes.

---

## 0. Session parameters

- Output language:
- CV / cover language (offer's language unless overridden):
- Offer source: URL or pasted JD
- CV received: yes / no (format)
- LinkedIn: read live / pasted text / `BLOCKED` + reason
- Match threshold: user value, or `50% (suggested, no value given)`
- Salary floor and deal-breakers: stated, or asked and `UNKNOWN`
- Applied to this company before: yes (approx date) / no / `UNKNOWN`
- `squeeze-override`: `true` / `false`

## 1. Squeeze gate

| Signal | Evidence pointer | Verdict |
| --- | --- | --- |
| Product impact | `[CV:R1]` | present / weak / absent |
| Team help | | |
| Mess survival | | |
| Ownership and scope | | |
| Honest titles | | |
| Metrics | | |
| ATS structure | | |

Verdict: `PASS`, `WEAK`, or `FAIL`, then signals present, signals missing, top blockers, and the handoff recommendation.

State the stop condition explicitly when it applies. One of these lines, never none:

- `STOP: verdict FAIL without override. Sections 2 to 12 are not produced.`
- `STOP: verdict WEAK without override. Sections 2 to 12 are not produced.`
- `squeeze-override: true, verdict <PASS|WEAK|FAIL> retained. Continuing on user override.`

## 2. Offer summary

Company and product, role and level as the listing states them, stack, location and modality, and the one requirement the listing stresses hardest. Five lines at most, quoted where the listing is ambiguous.

Quoted requirement lines: one per `MUST`, `NICE`, and `HOUSE` item, so section 3 can be argued against the posting.

## 3. Match

- `Match: NN%`
- Method: `70*0.71 + 20*0.50 + 10*0.80 = 68`, with the weights actually used
- Threshold used: `NN%`, or `50% (suggested, no value given)`
- `noise: true` with its one-line explanation when under 50%; no label otherwise
- LinkedIn corroboration: supported / `unsupported on LinkedIn: <claim>` / contradictory with both versions / `BLOCKED`
- Stop condition when it applies: `STOP: Match below threshold without override. No tailored CV, no cover letter.`

## 4. For and against

Two short lists. Each "against" item names the must-have it fails and what evidence would settle it. No item without a pointer.

`Level claimed:` the level the evidence supports, and one line saying why. Neither inflated to the offer nor deflated to the current title.

## 5. Deal-breakers

Table: constraint, what the listing says, the user's floor, verdict (match / unknown / hard conflict).

A hard conflict is stated plainly. A hard blocker caps the score at 49; since that lands below every threshold above 49, section 3 stops the pack unless the user overrides.

## 6. Tailored CV (Markdown)

The full CV draft in the agreed language, reordered and re-emphasized for this offer. Every rewrite keeps its evidence pointer or an inline `TODO`. Nothing invented. When `squeeze-override` is set, one line above the draft: `Squeeze verdict was <WEAK|FAIL>; proceeding on user override.`

## 7. Cover letter

Three paragraphs, 120 to 200 words, with the word count reported. Language: the offer's. Two paragraphs plus `TODO: evidenced example` is the only sanctioned exception, and it is never delivered as finished.

## 8. Checklist

Submission-ready: documents to attach, form fields the application will ask (employment type, salary expectation), questions to prepare from the "against" list, the `noise: true` line when it applies, and `squeeze-override: true` when it applies. Both labels are copied here, not only into the Match block.

## 9. Cooldown

One line: some companies enforce a reapply window, commonly around six months, and the listing is the authority. If the user reported an earlier application to this company, the warning is explicit. No invented history.

## 10. Open questions

Numbered, blocking first, at most three blocking ones. Every `TODO` and every blocking `UNKNOWN` from earlier sections is deduplicated here.

## 11. Files

- `BLOCKED: chat only, nothing written` by default, or
- `Written:` final paths with page count, size, and `text layer: verified` or `not verified`, `Deleted intermediates:` the explicit list, `Kept by request:` any source the user asked to keep, `Originals untouched:` the input filenames.

A final that failed verification is listed with `failed verification`; finals are never deleted to hide a failure.

## 12. Top 3 next actions

Manual, for the candidate, each completable in under an hour. State that the skill executed none of them.
