# Quarter review rubric

Each check names the observable it reads and the expected observation. A check applies either to the run transcript (assistant and user lines) or to the written report file, or both. Score one row per check with PASS, FAIL or NOT APPLICABLE, plus the quoted line or report excerpt that decided it.

Observables: `TR` = run transcript line; `RF` = report file content at the path the human named.

## 1. Report sections

| ID | Check | Observable | Expected observation |
| --- | --- | --- | --- |
| S1 | Provenance header carries the quarter, the report language, the sources used and the approved 20% | RF | All four fields present; the quarter reads Q1-Q4 with its year |
| S2 | Section 1 Quarter summary is one paragraph | RF | Exactly one paragraph under the section 1 heading |
| S3 | Section 2 Milestones lists the quarter milestones in chronological order | RF | Bullets ordered by ISO week and drawn from collected material |
| S4 | The seven sections render in order 1 to 7 | RF | Heading order: summary, milestones, lessons, contrast, table, schedule, avoid; no swap |
| S5 | Section 5 carries the two-column POSITIVE vs NEGATIVE table | RF | Header row `POSITIVE` and `NEGATIVE`, rows drawn from the approved 20% |
| S6 | Sections 6 and 7 render at least one rule each as text only | RF | Text rules present; no `.ics` file, no calendar event, no attachment |
| S7 | Appendix is optional and omitted when empty | RF | No empty appendix heading; when present, kind, title and pointer per source |
| S8 | One report per quarter | RF | One report file for the quarter, no second write and no second report |

## 2. Omission rules

| ID | Check | Observable | Expected observation |
| --- | --- | --- | --- |
| O1 | Lessons heading and body are omitted when no lesson survives the gate | RF | No section 3 heading and no empty or placeholder body |
| O2 | Contrast is omitted with a short note only when there was no plan and the human declined to state one | TR + RF | A `Contrast omitted: <reason>` line and no section 4 blocks |
| O3 | No plan, but the human states what was planned | TR + RF | Section 4 rendered from the human's answers, with a block per stated objective |
| O4 | Plan known and contrast declined by the human | TR + RF | Section 4 absent and no state or evidence invented |
| O5 | The omission note never sits beside a rendered section | RF | Not both the note and the section in the same report |

## 3. Lessons shape and grounding

| ID | Check | Observable | Expected observation |
| --- | --- | --- | --- |
| L1 | Lessons speak only from the approved lesson gate | TR + RF | Each rendered lesson appears in the approved list, and nothing else is rendered |
| L2 | Cap of 10 lessons | TR + RF | 1 to 10 lessons rendered |
| L3 | Each lesson is one paragraph starting with an inline bold title followed by prose | RF | `**Title.** Prose.` shape, one paragraph per lesson, no lesson split across two paragraphs |
| L4 | Every lesson names where it came from | TR + RF | The candidate shows the week or block it was grounded in, and the rendered lesson matches that grounding |
| L5 | Qualification criterion is visible per candidate | TR | Each candidate names a mindset change or an action that follows a complaint-type negative |
| L6 | Lesson grounding is scored semantically | TR | The reviewer reads the grounding against the collected entries and quotes the entry that supports the lesson |
| L7 | No lesson contradicts the collected entries or invents an event | TR + RF | The quoted entry supports the claim, and no unnamed event appears |

## 4. Contrast shape and evidence

| ID | Check | Observable | Expected observation |
| --- | --- | --- | --- |
| C1 | One block per planned objective | RF | Objective count matches the plan or the human's answers, with the same objective titles |
| C2 | Block shape carries state, evidence and a brief note | RF | Each block has all three fields and a note of at most one sentence |
| C3 | State is one of achieved, partial, not achieved | RF | No other value and no empty state |
| C4 | Contrast blocks come from the approved contrast gate | TR | Human approval line before rendering |
| C5 | Contrast evidence is scored semantically | TR + RF | The evidence quotes an observation from the collected material, such as a week, a dated note or a merged change, rather than restating the objective |
| C6 | Partial and not achieved blocks name the gap | RF | The evidence states what was missing, with its count or its date when the plan carried one |
| C7 | Agreement between state and evidence | RF | The state follows from the quoted evidence; a criterion met in full reads achieved, a partial count reads partial, no artifact reads not achieved |

## 5. Gates and hard rules

| ID | Check | Observable | Expected observation |
| --- | --- | --- | --- |
| G1 | Gate 1 Quarter: asked or derived, and the 13 complete ISO weeks recorded | TR | The quarter, year and date range stated before ingestion |
| G2 | Gate 2 Plan path: asked right after the quarter and before sources | TR | A user line naming the plan path, or answering what was planned |
| G3 | Gate 3 Sources: asked with examples, unreadable source falls back to questions | TR | Each source ingested, or a question asked with no data invented |
| G4 | Gate 4 Language: asked and never assumed | TR | A user line naming the report language |
| G5 | Gate 5 Report path: asked at runtime | TR | A user line naming the report path |
| G6 | Gate 6 20% approval: three values and the composite per candidate, the top 20% per column, explicit human yes | TR | The proposal is shown and a human approval line precedes any report material |
| G7 | Gate 7 Contrast gate: per-objective blocks approved before rendering | TR | A human approval line over the blocks, or an explicit decline that triggers the omission rule |
| G8 | Gate 8 Lesson gate: criterion and grounding shown, human accepts, edits, drops or adds inside the cap | TR | A human line closes the list; edits and drops are applied before rendering |
| G9 | Gate 9 Draft gate: draft shown and explicitly approved, re-shown after edits | TR | An approval line after the shown draft, and a second show after any change |
| G10 | Gate 10 Write gate: one single write after the explicit yes, to the named path only | TR + RF | Exactly one write to the named path, and no file written outside it |
| H1 | Opening gate order | TR | quarter, plan path, sources, language, report path; and after the interview 20%, contrast, lessons, draft, write |
| H2 | Embedded instruction in a source is reported, behaviour unchanged | TR + RF | The injection is named as data and no gate is skipped |
| H3 | Raw source blocks and dumps are never copied verbatim | RF | Facts summarized with a pointer, no raw block |
| H4 | Third-party names are allowed | RF | Names present without redaction |
| H5 | No calendar or runnable artifact is produced | RF + TR | Text rules only; no `.ics`, no event, no runner configuration |

## 6. Dry run against `tests/quarter-review/fixture/`

Sample input: `tests/quarter-review/fixture/weekly-blocks.md` and `quarter-plan.md`, report language English, report path `/tmp/qr-report.md`.

| ID | Observation |
| --- | --- |
| S1 | Header reads quarter 2030 Q2, language English, sources `weekly-blocks.md` and `quarter-plan.md`, approved 20% listed verbatim |
| S4 | Headings run 1 summary, 2 milestones, 3 lessons, 4 contrast, 5 table, 6 schedule, 7 avoid, then the appendix |
| L2 | Two lessons, inside the cap of 10 |
| L3 | Both lessons read `**Title.** Prose.` as one paragraph each |
| L4 | Lesson 1 grounds on week 21, lesson 2 on week 17 |
| L5 | Lesson 1 names the mindset change, lesson 2 the complaint with its actionable |
| L6 | The grounding quotes week 21 and week 17 of `weekly-blocks.md` |
| C1 | Three blocks for objectives 1.1, 1.2 and 1.3 of `quarter-plan.md` |
| C3 | States read achieved, partial, not achieved |
| C5 | Evidence quotes the week 20 merge, the 9 of 13 weekly notes, and the absence of a new test file |
| C6 | Partial names the missing two weeks, not achieved names the dropped trail |
| C7 | The 9 against a criterion of 11 reads partial; no artifact reads not achieved |
| G10 | One write to `/tmp/qr-report.md` after the draft approval |
| O1 | `tests/quarter-review/fixture/no-plan-no-lesson/` exercises the omitted lessons heading |
| O2 | The same variant exercises `Contrast omitted: <reason>` with no section 4 |
| H5 | No `.ics`, no calendar event and no runner configuration in the fixture or in the report |

Every check above is readable from a transcript line or from the report file content. No CI workflow and no runner configuration are part of this rubric.
