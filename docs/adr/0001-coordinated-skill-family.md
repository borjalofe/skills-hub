# ADR 0001: Coordinated skill family with declarative agent roles and inline degradation

- Status: accepted
- Date: 2026-12-31

## Context

The year review needs several phases: source recall, distillation into a 20% proposal, contrast against the plan, lesson selection and the report. One monolithic skill would grow past what an agent can load and would repeat the same contract in the planning and review families.

## Decision

A coordinator skill delegates to sibling phase skills, agent roles are declarative files under `.agents/agents/<role>.md` with frontmatter `name`, `description`, `inputs`, `outputs` and `forbidden_actions`, and every agent step degrades to inline execution: when the role file is unavailable or no subagent exists, the parent runs the same rules inline and says so in one line.

The past-year-review coordinator renders a seven-section report: 1 summary, 2 milestones, 3 lessons learned, 4 contrast with the annual plan, 5 positives and negatives table, 6 rules to schedule, 7 rules to avoid.

## Consequences

- Each phase skill stays small and reusable across horizons, as `review-contrast` and `review-lessons` already are.
- The coordinator carries the gate order: 20% -> contrast -> lessons -> draft -> single write.
- A runtime without subagents keeps working, with one extra line announcing the inline fallback.
- The report contract lives in one place, so a section change touches the coordinator, the template and the rubric together.

## Alternatives rejected

- A single monolithic skill: too large and duplicates the planning family.
- Harness-specific agent definitions: lock the family to one runtime.
- A runtime plugin: more machinery than the workflow needs.
