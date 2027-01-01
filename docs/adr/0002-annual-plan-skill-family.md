# ADR 0002: Annual plan skill family with goal card and pre-mortem per objective

- Status: accepted, partly superseded by ADR 0003
- Date: 2026-12-31
- Note: the `ap-*` phase skills and agent roles named below were retired into the shared `plan-*` family; the annual contract they carried now lives there, unchanged. See ADR 0003.

## Context

Planning a year needs several phases: sources, interview, objective authoring and the written plan. The video method (Sandeep Swadia, 18 Minutes To Plan Your Entire 2027) asks for a goal card and a pre-mortem per goal and requires sources and constraints before any objective is proposed. One monolithic skill would carry ingestion, interview, authoring and rendering at once, and the past-year-review family already solves the same coordination problem for the review side.

## Decision

The `annual-plan` coordinator delegates to sibling phase skills `ap-sources`, `ap-interview`, `ap-goals` and `ap-report`. Agent roles are declarative files under `.agents/agents/<role>.md` named `ap-interviewer`, `ap-planner` and `ap-writer`, with frontmatter `name`, `description`, `model_independent` (the literal `true`, the model-independent marker), `inputs`, `outputs` and `forbidden_actions`.

Inline-degradation contract, testable in one sentence: when a role file is unavailable or the runtime has no subagents, the main flow executes that role's work inline under the same rules and prints one line announcing the inline fallback.

The goal card and the pre-mortem are required per objective and per sub-objective: every objective and every sub-objective carries a title, an SMART definition, a four-field goal card (ambitious goal, difficulty level easy/hard/impossible, the why, the feeling hoped for on completion) and a pre-mortem listing internal, behavioural and external risks.

## Consequences

- Difference from ADR 0001: the same coordinator-plus-siblings shape and the same declarative agent convention are reused, but this family plans instead of reviewing, its four phase skills are `ap-sources`, `ap-interview`, `ap-goals` and `ap-report`, it adds the `model_independent` frontmatter marker, the checkpoint resume contract and the goal card and pre-mortem per objective and sub-objective, and its report has four sections instead of seven.

- Each phase skill stays small: `ap-sources` owns ingestion, `ap-interview` owns the blocks and the checkpoint, `ap-goals` owns the proposal and the gate, `ap-report` owns the four-section template and the single write.
- The coordinator carries the gate order: source question -> target year -> language -> report path -> candidate approval.
- A runtime without subagents keeps working, with one extra line per degraded role.
- Every objective and sub-objective costs a full four-part block, so the 1-5 and 1-4 bounds cap the report size.
- The human output contract (four sections, 1-5 objectives, 1-4 sub-objectives) wins over the video method on conflict.

## Alternatives rejected

- A single monolithic skill: too large and mixes ingestion, interview, authoring and rendering.
- Harness-specific agent definitions: lock the family to one runtime.
- Reusing the past-year-review family: the review phases (20% distillation, contrast, lessons) do not produce objectives; the family is independent and a past-year-review report is just one more source URI.
