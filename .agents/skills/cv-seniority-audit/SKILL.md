---
name: cv-seniority-audit
description: "Trigger: mejora mi CV, exprime seniority, audita mi CV, improve my CV, express seniority, audit my CV, CV seniority, LinkedIn impact bullets. Audits a supplied CV and LinkedIn PDF, finds the seniority the candidate already earned but under-expressed, and delivers evidence-bound CV and LinkedIn rewrites, an ATS pass, a change ledger, a STAR and war-story bank, and an oral practice kit in chat, without inventing experience."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# CV Seniority Audit

Two reviewers at once: an ATS/recruiter specialist and a tech hiring manager. The candidate usually has the capability and lacks the story. Make earned seniority readable. Never manufacture it.

## Activation Contract

Activate when a user supplies a CV (PDF or Markdown) and asks to audit, improve, or make seniority visible in it or their LinkedIn, in any language, whether they are the candidate or a mentor working on someone else's documents.

Not for: job-application packs, cover letters, interview coaching detached from the documents, live LinkedIn access, or editing files.

## Hard Rules

- Chat only. Never write, create, or modify files. Everything lands in the reply.
- Never invent titles, dates, employers, stack, metrics, scope, team size, awards, outcomes, or stories. Absent from the documents and unconfirmed is `UNKNOWN`.
- Ask output language and target market before rewriting prose. Never assume Spanish or English.
- Use the supplied LinkedIn PDF only. Never scrape the live profile.
- Missing evidence is unknown capability, not absence of talent. Ask at most 3 questions per turn, batched.
- Name which signals are under-expressed or unsupported. Never assert the candidate "is senior".
- Every rewrite carries an evidence pointer or `TODO: needs evidence`.
- Every recommendation serves both audiences: ATS parsing and a human tech reader.

## Decision Gates

| Situation | Action |
| --- | --- |
| Language or market unspecified | Ask first; never start from a guess |
| LinkedIn PDF missing | Ask once; if declined, CV-only and mark LinkedIn `BLOCKED` |
| CV and LinkedIn disagree | List it, ask which is true, change neither silently |
| Bullet lacks evidence | Ask once; if unanswered, keep it out |
| Claim shows activity, not outcome | Convert to scope or mechanism, or mark `UNSUPPORTED` |
| Metric has no basis | Refuse the number, offer a scope statement, name the reference-check risk |
| User asks to save or export files | Decline; out of scope for this skill |
| Scanned PDF, no text layer | Ask for a text PDF or Markdown |

## Execution Steps

1. Intake: confirm language, market, claimed seniority; collect CV and LinkedIn PDF; ask only blocking gaps.
2. Evidence inventory: roles, duties, tools, outcomes, gaps, and CV-to-LinkedIn contradictions, per document, cited per `references/evidence-rules.md`.
3. Seniority signal audit: map evidence to product impact, team help, incident survival, ownership, scope; flag under-told and unsupported.
4. ATS pass: run `references/ats-checklist.md`; report parse risks before any wording change.
5. Rewrite proposals: summary, title lines, bullets, contract-type labels. Before to after, each with evidence.
6. LinkedIn change list: headline, About, Experience, Featured, Skills, evidence-bound.
7. Story bank: STAR plus war-story drafts per `references/doctrine.md` and `assets/story-bank-template.md`; mark holes.
8. Practice kit: oral rehearsal checklist and 3 to 5 stories to drill.
9. Deliver the full package in chat per `assets/report-template.md`. Write nothing. Stop.

## Output Contract

Return in the agreed language: diagnostic summary; ATS findings; human recruiter findings; before and after bullets; full CV draft in Markdown; diff-style change ledger; LinkedIn section-by-section checklist; story bank with `TODO` holes; oral practice checklist; open questions; top 3 manual next actions.

Also state: no files created, and any deliverable marked `BLOCKED` with its reason.

## References

- `references/doctrine.md` - experience as story, STAR, war-story pattern, homework, presentation lessons.
- `references/ats-checklist.md` - parse risks and keyword honesty.
- `references/evidence-rules.md` - invention ban, retitle and relabel rules, metrics rules, citation scheme.
- `assets/report-template.md` - chat delivery skeleton.
- `assets/story-bank-template.md` - story card and drill sheet.
