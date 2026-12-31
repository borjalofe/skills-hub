# quarter-plan

Coordinator skill for planning a quarter: sources, interview, objective authoring and the written plan, each phase delegated to a shared sub-skill with `horizon=quarter-plan`.

## Purpose

Turn a chosen quarter and the material the human offers into one written quarter plan, with no invented answers and no write before explicit approval. The phase skills are shared with `annual-plan`, and `quarter-review` consumes `plan-sources` and `plan-interview` with `horizon=quarter-review`.

## Inputs

- The quarter to plan, asked at runtime; the next calendar quarter is suggested, never assumed.
- Optional source URIs (URL or local path), for example an annual plan report, notes or transcripts, ingested through `plan-sources` with `horizon=quarter-plan`.
- The interview answers, dictated in blocks through `plan-interview` with `horizon=quarter-plan`, or the fast path after an explicit lost-granularity confirmation.
- The report language and the report path, both asked at runtime.

## Entry gates

The coordinator runs six gates in this order:

1. Quarter, suggesting the next calendar quarter.
2. Sources question, before any other planning question.
3. Language.
4. Report path.
5. Candidate approval, before anything is rendered.
6. Draft approval, before the single write.

## Horizon contract

- 1-5 objectives.
- Each objective carries a title, a SMART definition, a four-field goal card and a pre-mortem.
- Each objective carries weekly actions on the complete ISO weeks of the quarter, one per week, labelled with the ISO week number and the Monday-to-Sunday range, in chronological order.
- The sources section appears whenever at least one source was used.
- At most one bounded verbatim block enters the report: the chosen annual sub-objective, flagged with its source URI.

## Outputs

One report written once to the named path, built from the `plan-report` template, after the draft approval gate. When the flow stops, the coordinator reports the reason, the blocking gate and what would unblock it.

## How to run the family

1. Ask for the quarter, then for sources, then for language and report path.
2. Hand the sources to `plan-sources` and the interview to `plan-interview`, both with `horizon=quarter-plan`.
3. Hand the candidates to `plan-goals` with `horizon=quarter-plan`, show them, and wait for approval.
4. Hand the approved objectives to `plan-report` with `horizon=quarter-plan`, show the draft, and write once after the explicit yes.

Agent roles `plan-interviewer`, `plan-planner` and `plan-writer` live under `.agents/agents/`; when a role file is unavailable or the runtime has no subagents, the coordinator runs that role inline, says so in one line and keeps every rule and gate.

The decision record is `docs/adr/0003-quarter-plan-and-shared-plan-skills.md`.
