# ADR 0003: Quarter plan family on horizon-generic shared plan sub-skills

- Status: accepted
- Date: 2026-12-31

## Context

Planning a quarter repeats the phases the annual plan already has: sources, a block interview with a checkpoint, objective authoring with a goal card and a pre-mortem, and a written report. The quarter differs from the year in its period, its 13 complete ISO weeks, its 1-5 objective bound and its weekly actions. Duplicating the four phase skills would leave two copies of the same gates, the same checkpoint contract and the same template contract to keep in sync, and the review side already needs the same source and interview phases for the quarter review.

## Decision

The shared planning sub-skills `plan-sources`, `plan-interview`, `plan-goals` and `plan-report` are horizon-generic: each requires a `horizon` parameter, keeps identical rules for every horizon and carries only the horizon detail that period adds.

`quarter-plan` is a coordinator like `annual-plan`: it carries the gate order, delegates each phase to the shared sub-skills with `horizon=quarter-plan`, names the agent roles `plan-interviewer`, `plan-planner` and `plan-writer` for the three agent steps, and degrades each role to inline execution in one announced line when the role file is unavailable or the runtime has no subagents.

The quarter coordinator owns the gate order: quarter question first, suggesting the next calendar quarter, then the sources question, the report language, the report path, the candidate approval and the draft approval before the single write.

The quarter horizon contract: 1-5 objectives, each with a title, a SMART definition, a four-field goal card, a pre-mortem and weekly actions on the complete ISO weeks of the quarter; the sources section whenever a source was used.

The families served by the shared sub-skills are `annual-plan` and `quarter-plan` on the planning side and `quarter-review` on the review side: `quarter-review` consumes `plan-sources` and `plan-interview` with `horizon=quarter-review`.

One shared family serves both planning horizons. The annual contract that still lived in the `ap-*` copies moved into the shared sub-skills and those copies were retired: the two-section annual report shape with nested sub-objectives and the annual validator now live in `plan-report`, the eight annual interview blocks in `plan-interview/references/annual-interview-blocks.md`, the 1-4 sub-objective bound and the five SMART criteria in `plan-goals`, and the ingestion detail in `plan-sources/references/source-ingestion.md`. The annual output contract, the counts and the gates are unchanged by the migration; the annual validator keeps its rules and changes only its path. One template contract, `plan-report/assets/report-template.md`, selects the two-section annual shape or the four-section quarter shape by horizon.

The bounded verbatim exception: exactly one pasted block is allowed in a plan report, the chosen annual sub-objective, flagged with its source URI. No other verbatim block is permitted.

## Consequences

- One copy of the sources, interview, authoring and rendering contracts serves every planning horizon, so a gate fix lands once. `annual-plan` and `quarter-plan` both delegate to it and no horizon-specific copy of the phase skills remains.
- The coordinator stays small: it owns the gate order and the quarter question, and nothing else.
- `quarter-review` reuses the same source and interview phases with its own horizon value, so the review side needs no new ingestion or recall code.
- Every objective costs a full four-part block plus its weekly actions, so the 1-5 bound caps the report size.
- Residual risk of the bounded verbatim exception: a pasted annual sub-objective carries the annual wording into the quarter report, so if the annual plan changes later the two documents diverge. The exception is capped at one block, the block must carry its source URI, and everything else is summarized in prose, so the divergence stays traceable and bounded.

## Alternatives rejected

- Duplicating the four phase skills for the quarter horizon: two copies of the same gates and contracts to keep in sync.
- One monolithic `quarter-plan` skill: too large, and mixes ingestion, interview, authoring and rendering.
- Quarter-specific skills named after the prefix, like the annual `ap-*` copy: the same duplication under another name.
- Horizon detail inside the coordinator instead of the sub-skill: the coordinator would grow with every horizon and the sub-skills would stay blind to the period they serve.
- No verbatim exception at all: the quarter objective inherits an approved annual sub-objective, and paraphrasing it would lose the wording the human already approved.
