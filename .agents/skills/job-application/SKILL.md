---
name: job-application
description: "Trigger: prepara esta candidatura, match de oferta, CV a medida, audita si mi CV está exprimido, prepare this application, job match, tailor my CV, is my CV squeezed, job-application. Runs a squeeze-first job application in chat: audits whether the CV already expresses earned seniority and hands off to cv-seniority-audit when it does not, then scores one Match against the offer against a single user threshold with 50% suggested, labels anything under 50% as noise, and delivers an offer summary, tailored CV, short cover letter and checklist, with optional PDF generation that deletes its own intermediates."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# Job Application

One offer, one candidacy. Audit before tailoring: a CV that hides earned seniority produces a pack that cannot rescue the application.
## Activation Contract

Activate when the user supplies a job offer (URL or pasted text) plus a CV (PDF or Markdown) and asks to prepare, score, or tailor that application, or asks whether the CV is already squeezed before applying.

Not for: the seniority rewrite, ATS pass, story bank, or LinkedIn change list owned by `cv-seniority-audit`; detached coaching; padding a profile to clear a threshold.

## Hard Rules

- Chat only by default. Write files only after the drafts exist, only on an explicit yes, only to a path the user names.
- Never invent employers, titles, dates, stack, metrics, motivation, or anecdotes. Absent and unconfirmed is `UNKNOWN`.
- The squeeze gate runs first, always, before Match is final and before any draft exists.
- Do not re-implement `cv-seniority-audit`. Name the handoff with its scorecard, and continue only when the user overrides.
- One threshold, no middle band, no soft second ask. A Match under 50% carries `noise: true` in the Match block, the checklist, and the closing line, even under a lower threshold or an override; never inside the CV or the cover letter.
- Never claim the candidate is senior. State the level the evidence supports in the `Level claimed` line, plus the expressed signals and the missing ones.
- Live LinkedIn is preferred. A wall or login means `BLOCKED`, never a simulated read.
- Reply in the user's language; write the CV and cover letter in the offer's language unless overridden.
- No private knowledge-base paths, internal link syntax, personal salary rules, or host-specific brand files.

## Decision Gates

| Situation | Action |
| --- | --- |
| Offer or CV missing | Ask for it; never infer requirements, never draft from memory |
| LinkedIn URL missing | Ask once; if declined, CV-only and `BLOCKED` |
| LinkedIn wall or login | Declare `BLOCKED`, accept pasted text as the fallback |
| Squeeze weak or fail | Recommend the handoff with the scorecard and top blockers |
| User dismisses the handoff | Proceed, record `squeeze-override`, never call the CV squeezed |
| Squeeze fail, no override | Deliver the gate and the offer read only; draft nothing |
| Threshold missing | Ask once, suggest 50%, then use the user's number; if none is given, apply 50% and label it as suggested |
| Salary floor or deal-breakers missing | Ask before the final proceed recommendation |
| Match below threshold | Stop the tailored pack unless the user explicitly overrides |
| Applied to the same company recently | Warn about the reapply window; invent no history |
| Files requested | Ask the path, write finals only, delete intermediates |

## Execution Steps

1. Intake: offer, CV, LinkedIn URL, output language, threshold, salary floor, deal-breakers, and whether the user already applied to this company. At most three questions per turn.
2. Squeeze audit per `references/squeeze-gate.md`: pass, weak, or fail, with a per-signal scorecard and an explicit handoff when it fails.
3. On weak or fail, stop unless the user overrides. Record `squeeze-override` when they do.
4. Offer summary and Match per `references/match-rubric.md`: must, nice, and house lists, one score, one method line, for and against, LinkedIn corroboration.
5. Compare the listing against the deal-breakers, then apply the user's threshold and the noise rule.
6. Below threshold without override: deliver the read and stop. Otherwise draft the CV and the cover letter per `references/cover-rules.md`, then the checklist.
7. Ask whether to generate PDFs. If yes, follow `references/pdf-generation.md`: finals only, intermediates deleted, paths reported.

## Output Contract

Proceeding: squeeze scorecard and verdict with the override flag; offer summary; Match with its method line, for and against, and the LinkedIn corroboration line; `noise: true` when under 50%; the threshold used and whether 50% was suggested; tailored CV; cover letter; checklist; cooldown note; three next actions; one line on whether anything was written.

Stopped: the gate result, the offer read, the reason for stopping, and what would unblock it.

## References

- `references/squeeze-gate.md` - the seven signals, narrative gaps, verdicts, override recording.
- `references/match-rubric.md` - scoring, LinkedIn drift, threshold and noise rules with worked cases.
- `references/cover-rules.md` - three-paragraph structure and banned filler.
- `references/pdf-generation.md` - consent, finals only, intermediate cleanup.
- `references/candidatura-patterns.md` - the portable patterns and what was dropped on purpose.
- `assets/report-template.md` - chat delivery skeleton.
