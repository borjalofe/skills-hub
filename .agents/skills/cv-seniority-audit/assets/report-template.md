# Report Template

Delivery skeleton for the chat package. Keep section order. Omit nothing; mark `BLOCKED` or `N/A` with a reason instead of deleting a section.

Fill rules:

- Cite evidence with the scheme in `references/evidence-rules.md`.
- Every `TODO` also appears in section 11.
- Never write to disk. This whole document is the reply.

---

## 0. Session parameters

- Output language:
- Target market / geography:
- Claimed seniority:
- Documents received: CV (format), LinkedIn (yes / no / `BLOCKED`)
- Job description provided: yes / no, with a note that specialization is not the default

## 1. Diagnostic summary

Three to six lines. What the candidate has earned, what the documents hide, what they do not support. Add the counts: `document-caused findings` versus `evidence-gap findings`.

## 2. ATS findings and fixes

Table: check, status (PASS / RISK / FAIL), location, fix. Ordered by severity.

## 3. Human and tech-recruiter findings and fixes

Table: finding, why a hiring manager reacts that way, fix. Cover impact, ownership, trade-offs, production pain, collaboration, scope, systems thinking. No filler observations.

## 4. Seniority signal audit

| Signal | Evidence present | Expression in document | Verdict |
| --- | --- | --- | --- |
| Product impact | `[CV:R1]` | weak, activity only | under-expressed |
| Team help | | | |
| Incident survival | | | |
| Ownership | | | |
| Scope | | | |

Verdict values: `well expressed`, `under-expressed`, `unsupported`, `absent`.

## 5. Before and after: CV bullets

For each bullet:

```
BEFORE: <verbatim>
AFTER:  <proposed>
EVIDENCE: [CV:R2] <quoted fragment that supports it>
CHANGE: <what moved: scope, mechanism, outcome, ownership>
```

Include title-line and summary rewrites in the same format. Contract-type label removals go here, with the honest formal title preserved when it is checkable.

## 6. Full rewritten CV draft

Complete Markdown CV in the agreed language. Keep `TODO: <missing fact>` inline where evidence is missing, so the draft is never mistaken for finished.

## 7. Change ledger

Diff-style, both documents:

```
CV / Experience 2 / bullet 3
- <old line>
+ <new line>
Reason: <one line>  Evidence: [CV:R2]

LI / About / paragraph 1
- <old line>
+ <new line>
Reason: <one line>  Evidence: [LI:E2]
```

When LinkedIn is `BLOCKED`, write one line: `BLOCKED: no LinkedIn PDF supplied; change list omitted.`

## 8. LinkedIn edit checklist

Section by section, in this order: Headline, About, Experience (per role), Featured, Skills, Education and Certifications, Activity if relevant. Each item: current state, proposed state, evidence, and whether it is a copy-paste or a rewrite.

Flag CV-to-LinkedIn inconsistencies explicitly: dates, titles, employers, numbers.

## 9. Story bank

Use `assets/story-bank-template.md`. Three to five stories, each fully filled or explicitly `TODO`. No story without evidence reaches the practice kit.

## 10. Oral practice checklist

- Three to five drills, each naming the story and the beats to hit.
- Timing guidance, delivery notes, and what the first awkward attempt should feel like.
- One instruction for rehearsing aloud, since silent reading does not transfer.

## 11. Open clarifying questions

Numbered, maximum three blocking questions plus a separate list of non-blocking ones. Deduplicate every `TODO`.

## 12. Top 3 next actions

Manual, for the candidate. Concrete, ordered, each one completable in under an hour. State that the skill executes none of them.

## 13. Delivery boundary note

State: no files were created or modified; every deliverable is in this reply; what is `BLOCKED` and why.
