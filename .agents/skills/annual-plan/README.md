# annual-plan

Coordinator skill for planning a year: sources, interview, objective authoring and the written plan, each phase delegated to a shared sub-skill with `horizon=annual-plan`.

## Purpose

Turn a target year and the material the human offers into one written annual plan, with no invented answers and no write before explicit approval. The phase skills are shared with `quarter-plan`, and `quarter-review` consumes `plan-sources` and `plan-interview` with `horizon=quarter-review`.

## Inputs

- The target year, asked at runtime; the next calendar year is the default, never assumed.
- Optional source URIs (URL or local path), for example long-term goals, previous years' reviews, notes or transcripts, ingested through `plan-sources` with `horizon=annual-plan`.
- The interview answers, dictated in blocks through `plan-interview` with `horizon=annual-plan`, or the fast path after an explicit lost-granularity confirmation.
- The report language and the report path, both asked at runtime.

## Entry gates

The coordinator runs six gates in this order:

1. Sources question, before any other planning question.
2. Target year, suggesting the next calendar year.
3. Language.
4. Report path.
5. Candidate approval, before anything is rendered.
6. Draft approval, before the single write.

## Year contract

- 1-5 objectives, each with 1-4 sub-objectives.
- Each objective and each sub-objective carries a title, a SMART definition, a four-field goal card and a pre-mortem.
- The sources section appears whenever at least one source was used and is omitted when there were none.
- No section outside the `plan-report` template and no free appendix is rendered.

## Outputs

One report written once to the named path, built from the `plan-report` template, after the draft approval gate. When the flow stops, the coordinator reports the reason, the blocking gate and what would unblock it.

## How to run the family

1. Ask for sources, then for the target year, then for language and report path.
2. Hand the sources to `plan-sources` and the interview to `plan-interview`, both with `horizon=annual-plan`.
3. Hand the candidates to `plan-goals` with `horizon=annual-plan`, show them with their counts, and wait for approval.
4. Hand the approved objectives to `plan-report` with `horizon=annual-plan`, show the draft, and write once after the explicit yes.

Agent roles `plan-interviewer`, `plan-planner` and `plan-writer` live under `.agents/agents/`; when a role file is unavailable or the runtime has no subagents, the coordinator runs that role inline, says so in one line and keeps every rule and gate.

The decision record is `docs/adr/0002-annual-plan-skill-family.md`, extended by `docs/adr/0003-quarter-plan-and-shared-plan-skills.md`.
