# Evidence Rules

The audit is a documentary exercise. Everything in the rewrite must trace to a line in the supplied documents or to a statement the candidate confirmed in this session.

## Citation scheme

Tag every claim you keep, tighten, or add:

| Tag | Meaning |
| --- | --- |
| `[CV:R2]` | CV, experience entry 2, in document order |
| `[CV:S]` | CV summary or headline |
| `[CV:SK]` | CV skills section |
| `[LI:ABOUT]` | LinkedIn About |
| `[LI:E3]` | LinkedIn experience entry 3 |
| `[U]` | User stated it in this session; quote the words back |
| `[CALC]` | Calculated from cited inputs; show the arithmetic |
| `TODO` | Hole. Needs a fact before the sentence can be used |

A rewrite without a tag is a defect. Say so yourself before delivering.

## Invention ban

Forbidden, in every deliverable including stories, headline, and oral kit:

- job titles the employer never used
- employment dates, start or end
- employers, clients, or team names
- technologies, frameworks, or tools not named in the source
- metrics, percentages, money, latency, uptime, conversion, cost
- scope: users, services, requests, revenue, headcount
- awards, certifications, publications, degrees
- outcomes: "reduced", "increased", "saved", "scaled" without the underlying evidence
- anecdotes or dialogue in stories

When a line needs one of these and it is absent, write the sentence with `TODO` in place of the missing fact and list it under open questions.

## Retitle and relabel rules

Presentation of a role can change when the described work supports it. Employment facts cannot.

Allowed:

- Replacing a vague or internal label with the market title for the same work, for example "Software Developer" to "Backend Engineer", when duties in the source match the market title.
- Promoting a buried scope statement into the title line, for example adding "platform serving 4 teams" when the source says it.
- Removing contract-type metadata from the headline and title line: "internship", "practicas", "trainee", "contrato de formacion", "becario", when the described duties are normal delivery work. Dates, employer, and duties stay truthful.
- Reordering entries so real delivery work reads as work experience, not as a footnote.
- Splitting one overloaded entry into responsibilities that reflect actual ownership.

Forbidden:

- changing employer, dates, or seniority of a formal role
- presenting a self-taught or internal label as a company-granted title in a place where a checker would verify it
- claiming a title the candidate would not defend in a follow-up interview
- keeping the contract label in the CV while describing zero delivery work, or claiming delivery that the source does not contain

Always show the change as `before -> after [evidence]` and, when the formal title is a checkable fact, keep both: `Backend Engineer (hired as intern)` is honest and still reads as senior work.

If the candidate later fills an application form asking for employment type, they answer truthfully. The CV is a presentation of scope; it is not a place to falsify a record.

## Metrics rules

A number is allowed only with one of these three bases:

1. `[CV:...]`, `[LI:...]`, or `[U]` already states the number. Reuse it verbatim, no rounding up.
2. `[CALC]` from cited inputs. Show the arithmetic next to the proposal, for example `4 teams x 3 deploys/week = 12 deploys/week [CALC from CV:R2 + U]`.
3. `[U]` confirmed estimate with a stated basis, for example "candidate confirms roughly 30% because the p95 chart went from 900ms to 600ms".

Rejected:

- "% estimated" with no basis
- ranges presented as facts
- numbers copied from the job description instead of from the candidate
- two different numbers for the same fact in CV and LinkedIn left unreconciled

When no number survives these rules, replace it with a scope or mechanism claim: what changed, for whom, by what design, and what would have broken otherwise. Scope and design read as senior; invented percentages read as a liability in the interview.

## Unsupported claims

A claim the documents gesture at but do not support gets one of three dispositions:

- `ASK` when a short question would settle it. Batch these, maximum 3 per turn.
- `UNSUPPORTED` when the user cannot or will not evidence it. Keep it out of the draft and say why.
- `DROP` when the claim belongs to a different employer, year, or project than presented.

Never polish an unsupported claim into a better sentence. A tighter sentence on a hollow claim only moves the failure to the interview.

## Document-caused versus evidence-gap

For every finding, name which side it comes from:

- `document-caused` - the source already contains the evidence, the presentation hides it. Fix it and cite the line.
- `evidence-gap` - the source has no evidence. Ask, do not fill.

Report both counts. A candidate with many `document-caused` findings is usually closer to the market than they think.
