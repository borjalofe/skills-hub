# Squeeze Gate

Squeezed means the document already states the seniority the candidate earned. Tailoring cannot add it, so this gate runs before Match is final and before any draft exists.

The doctrine is shared with `cv-seniority-audit`: experience is a story, and the capability is usually present while the telling is missing. This skill only decides pass, weak, or fail, names the blockers, and recommends the handoff. The rewrite pipeline, story bank, and ATS pass belong to the sibling skill.

## The seven signals

Judge each one from evidence in the CV plus LinkedIn, never from adjectives.

| Signal | Present when | Missing when |
| --- | --- | --- |
| Product impact | A bullet names what changed for users, the business, or a downstream team | Bullets list duties, tickets, or technologies only |
| Team help | Evidence of unblocking, reviewing, mentoring, or onboarding others | Collaboration appears only as a tool list |
| Mess survival | An incident, migration, or deadline is told with the recovery | Only the happy path is described |
| Ownership and scope | The candidate owned a surface, a service, or an outcome end to end | Work is described as tasks assigned and closed |
| Honest titles | Formal title plus real scope, contract labels not undercutting delivery work | A senior body of work sits under a junior or trainee label with no scope line |
| Metrics | Numbers that exist in the source or are confirmed, with a basis | Numbers with no origin, or no numbers where scope was available |
| ATS structure | Parseable headings, dates, roles, plain formatting | Columns, tables, graphics, or text inside images |

A signal counts only with a pointer: a document line, or a statement the candidate confirmed in this session. This gate produces no rewrites.

## Narrative gaps to flag

- Duties with no outcome: the candidate did the work, the document never says what it changed.
- Buzzwords with no artifact: "high impact", "scalable", "passionate" with nothing behind them.
- Headline seniority unsupported by the bullets: the summary claims a level the body never shows.
- CV and LinkedIn contradicting each other on dates, titles, employers, or numbers.
- One overloaded entry hiding several real responsibilities in a single line.

## Verdicts

- `PASS` - most signals are present and stated. Continue to Match.
- `WEAK` - evidence exists but is buried, or two or more signals are unexpressed. Recommend the handoff first and stop; continue only after an explicit override.
- `FAIL` - duty-only or activity-only. Every bullet describes tasks. Recommend the handoff and do not draft.

## Handoff block

When the verdict is `WEAK` or `FAIL`, emit exactly this before anything else:

```
SQUEEZE: <WEAK|FAIL>
Signals present: <list>
Signals missing: <list>
Top blockers:
1. <blocker with the document pointer>
2. ...
Handoff: cv-seniority-audit rewrites this CV and builds the story bank.
Proceed anyway? Say so in your own words, for example "continue unsqueezed", to override.
```

Then stop. Do not draft the tailored CV or the cover letter until the user overrides or a squeezed CV arrives.

## Override

An override is any sentence from the user in this session saying they want to continue despite the verdict. The suggested phrase is an example, not a password: "go ahead", "sí, seguí", or "continue anyway" all count. Silence, a topic change, or a question does not. When it happens:

- record `squeeze-override: true` in the session parameters and in the checklist section of the delivery;
- keep the verdict and the blockers visible in the output, never softened;
- continue to Match and drafting as normal;
- never write or imply that the CV now expresses the missing signals.

An override is per candidacy. It does not carry to the next application, and it never converts a `FAIL` into a `PASS`.

## What this gate does not do

It does not propose new bullets, retitle roles, rewrite the summary, run the ATS checklist in depth, or build stories. Those are the sibling skill's job, and duplicating them here would produce two half-audits instead of one complete one.
