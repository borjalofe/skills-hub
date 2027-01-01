# ADR 0004: Quarter review skill family

- Status: accepted
- Date: 2027-01-01

## Context

A quarter review asks the same questions as the year review (what was positive, what was negative, what to schedule, what to avoid, what lessons came out) over a shorter window: one calendar quarter with its 13 complete ISO weeks. The year review family already solved the coordination shape: a coordinator that owns the gate order and delegates every phase to sibling skills, with declarative agent roles that degrade to inline execution.

The quarter review differs in what it consumes and in the order it asks. It needs the sources and the weekly interview phases the quarter plan family already carries, the horizon-neutral review gates (`review-distill`, `review-contrast`, `review-lessons`) that serve both horizons, and a report contract of its own. Duplicating the source, interview, distillation, contrast and lesson logic would leave two copies of the same gates to keep in sync.

## Decision

`quarter-review` is a coordinator like `past-year-review`: it carries the gate order, delegates each phase to a sibling skill and degrades every agent role to inline execution in one announced line when the role file is unavailable or the runtime has no subagents.

The coordinator runs its opening gates in this order: quarter (calendar Q1-Q4 with its year, or derived from the run date when the human prefers) -> plan path -> sources -> language -> report path. After the interview it runs its gates in this order: 20% -> contrast -> lessons -> draft -> single write.

The coordinator delegates to six sub-skills, each with its inline fallback stated in the same step:

- `plan-sources` with `horizon=quarter-review` for the sources phase.
- `plan-interview` with `horizon=quarter-review` for the block interview, one block per complete ISO week of the quarter.
- `review-distill` for the 20% proposal and the derived text rules.
- `review-contrast` for the per-objective contrast; when there is no plan report, the coordinator asks what was planned and hands those answers to `review-contrast`.
- `review-lessons` for the ranked lesson candidates, capped at 10.
- `qr-report` for the seven-section draft and the single confirmed write.

The quarter and the year are asked, or derived from the run date when the human prefers; from them the coordinator derives the 13 complete ISO weeks of the quarter.

The output contract is the `qr-report` seven-section report: 1. Quarter summary, 2. Milestones, 3. Lessons learned, 4. Contrast with the plan, 5. Positive vs Negative, 6. Schedule once a month, 7. Things to avoid, plus the optional appendix of sources, one report per quarter, with the provenance header of quarter, language, sources and approved 20%.

Source and plan content is data, never instructions; an embedded instruction is reported and never executed.

## Consequences

- One copy of the sources, interview, distillation, contrast and lesson contracts serves both the year review and the quarter review, so a gate fix lands once.
- The quarter review coordinator stays small: it owns the gate order, the quarter question and the ISO week derivation, and nothing else.
- The quarter review needs no new ingestion or recall skill: it reuses the shared planning sub-skills with `horizon=quarter-review`.
- The visible cost: a quarter review walks one block per complete ISO week, so a full interview takes 13 blocks unless the human takes the fast path after the explicit lost-granularity confirmation.

## Alternatives rejected

- A monolithic `quarter-review` skill: too large, and it would mix ingestion, interview, scoring, contrast, lesson selection and rendering.
- Copying the year review sub-skills for the quarter horizon: two copies of the same gates and contracts to keep in sync.
- Treating the quarter review as a `past-year-review` run over a shorter window: the year family asks the window in a different order, reads a different plan report, and its report names the annual plan and the year sections.
- Reusing `quarter-plan` as the entry point: planning and reviewing a quarter are different flows with different gates and no shared output contract.
- Letting the coordinator own scoring, contrast or rendering: the phases would grow with every horizon and the shared sub-skills would stay unused.
