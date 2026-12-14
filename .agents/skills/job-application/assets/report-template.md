# Report Template

Delivery skeleton for one candidacy. Keep the section order. Mark a section `BLOCKED` or `N/A` with a reason instead of deleting it.

Fill rules:

- Cite evidence with the scheme in `cv-seniority-audit/references/evidence-rules.md`: `[CV:R2]`, `[LI:ABOUT]`, `[U]`, `[CALC]`, `TODO`.
- Every `TODO` also appears in section 10.
- Nothing here is written to disk unless section 11 records an explicit yes.

---

## 0. Session parameters

- Output language:
- CV / cover language (offer's language unless overridden):
- Offer source: URL or pasted JD
- CV received: yes / no (format)
- LinkedIn: read live / pasted text / `BLOCKED` + reason
- Match threshold: user value, or "suggested 50%, user confirmed <value>"
- Salary floor and deal-breakers: stated / asked-and-unknown
- `squeeze-override`: true / false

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

Verdict: `PASS`, `WEAK`, or `FAIL`. Then: signals present, signals missing, top blockers, handoff recommendation, and the override line when set.

If the verdict is `FAIL` and no override exists, stop after this section plus section 2 and say plainly that no draft was produced.

## 2. Offer summary

Five lines at most: company and product, role and level as stated, stack, location and modality, and the one requirement the listing stresses hardest. Quote the listing where it is ambiguous.

## 3. Match

- `Match: NN%`
- Method: one line with the arithmetic, for example `70*0.71 + 20*0.50 + 10*0.80 = 62`
- Threshold used: `NN%` (user value; note if 50% was only suggested)
- `noise: true` with the explanation when under 50%, otherwise omit the label entirely
- LinkedIn support or drift: supported / silent / contradictory / `BLOCKED`

## 4. For and against

Two short lists. Each "against" item names the must-have it fails and what evidence would settle it. No item without a pointer.

## 5. Deal-breakers

Table: constraint, what the listing says, user's floor, verdict (match / unknown / hard conflict). Hard conflicts are stated plainly, not softened.

## 6. Tailored CV (Markdown)

The full CV draft in the agreed language, reordered and re-emphasized for this offer. Every rewrite keeps its evidence pointer or an inline `TODO`. Nothing invented. When `squeeze-override` is set, add one line above the draft: `Squeeze verdict was <WEAK|FAIL>; proceeding on user override.`

## 7. Cover letter

About three paragraphs, 120 to 200 words, with the word count reported. Language: the offer's. If a paragraph depends on a missing input, mark it `TODO` rather than inventing.

## 8. Checklist

Submission-ready list: documents to attach, fields the application form will ask (employment type, salary expectation), questions to prepare from the "against" list, and the `noise: true` reminder when it applies.

## 9. Cooldown

One line: companies often apply a roughly six month reapply window; if the user reported an earlier application to this company, the warning is explicit. No invented history.

## 10. Open questions

Numbered, blocking first, at most three blocking ones. Every `TODO` from earlier sections is deduplicated here.

## 11. Files

- `BLOCKED: chat only, nothing written` by default, or
- `Written:` final paths with page count, size, and text-layer check, `Deleted intermediates:` the explicit list, `Kept by request:` any source the user asked to keep, `Originals untouched:` the input filenames.

## 12. Top 3 next actions

Manual, for the candidate, each completable in under an hour. State that the skill executed none of them.
