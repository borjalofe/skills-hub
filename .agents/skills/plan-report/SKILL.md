---
name: plan-report
description: "Trigger: plan-report, write the plan, plan template, render the plan, escribir el plan, informe del plan. Shared planning sub-skill, parametrized by horizon: renders the two-section annual report with nested sub-objectives and the four-section quarter report from one template contract, with per-objective subsections, weekly actions on complete ISO weeks, an optional sources section, one bounded verbatim block flagged with its URI and a single confirmed write after explicit draft approval."
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.0"
---

# Plan Report

Render the plan once, exactly as approved, and write it once after an explicit yes. The same rules serve every planning horizon.

## Activation Contract

Activate when a planning flow of the family reaches its report step with approved objectives, or when the user asks to render or write a plan report from already approved material. Called by `annual-plan` and `quarter-plan`.

Not for: running the validators shipped in `assets/`; the interview (`plan-interview`); objective proposal (`plan-goals`); source ingestion (`plan-sources`).

## Horizon Parameter

- `horizon` is required. Accepted values: `annual-plan`, `quarter-plan`. If it is missing, ask once.
- One template contract, `assets/report-template.md`, serves both horizons: `horizon=annual-plan` renders its two-section shape with nested sub-objectives, `horizon=quarter-plan` renders its four-section shape.

## Hard Rules

- The template lives in `assets/report-template.md` and selects the shape by horizon: two sections for `annual-plan` and four sections for `quarter-plan`.
- Render only approved content. Never render a draft candidate or an unconfirmed objective.
- For the annual horizon: the objectives section holds 1 to 5 objectives and each objective carries 1 to 4 sub-objective subsections nested under it; every objective and every sub-objective carries its title plus the SMART, goal card and pre-mortem subsections.
- For the quarter horizon: the objectives section holds 1 to 5 objectives; each objective has a subsection with its title, its SMART definition, a goal-card subsection and a pre-mortem subsection; each objective also has its weekly actions subsection.
- Weekly actions follow the complete ISO week rule: one action per complete ISO week whose Monday and Sunday lie inside the quarter, each in its own section with a title and its SMART definition, labelled with the ISO week number and the Monday-to-Sunday date range, in chronological order.
- The sources section appears whenever at least one source was used, listing kind, title and URI, and is omitted otherwise.
- One bounded verbatim copy is allowed: the chosen annual sub-objective block, flagged with its source URI. No other pasted block is allowed.
- Show the draft first; write once, only after the human's explicit approval, to the path asked at runtime. Never write before that approval and never write twice.
- Reply in the user's language.

## Decision Gates

| Situation | Action |
| --- | --- |
| `horizon` missing | Ask once; never guess |
| Objectives not approved | Stop; render nothing until the gate passes |
| Source was used | Render the sources section with kind, title and URI |
| No source was used | Omit the sources section |
| A verbatim block is wanted | Allow only the one annual sub-objective block, flagged with its URI |
| A second verbatim block is wanted | Refuse it; summarize the rest in prose |
| Draft ready | Show it and ask for explicit approval |
| Human requests a change | Apply it, show the draft again and re-ask |
| Explicit approval given, path missing | Ask for the path; never invent one |
| Write already done | Never write twice; report the path |
| Weekly action outside the complete ISO weeks | Refuse it; the action belongs to another week or another quarter |

## Execution Steps

1. Resolve `horizon`. If it is missing, ask once and stop.
2. Load `assets/report-template.md`, take the shape of the resolved horizon and fill its sections from approved material only.
3. For the annual horizon, render the objectives (1 to 5) with their nested sub-objectives and the shared sources section; for the quarter horizon, render the objectives (1 to 5) with their subsections and the weekly actions on the complete ISO weeks in chronological order.
4. Include the sources section when a source was used; otherwise omit it.
5. Add the single permitted verbatim block, if any, flagged with its source URI.
6. Show the draft and ask for explicit approval. Apply changes and re-show until approved.
7. After approval, write once to the path asked at runtime and report the path.

## Output Contract

The draft shown for approval; after the explicit yes, the single write reported with its path, the sections rendered and whether the sources section is present.

Stopped: the reason, the gate that blocked it, and what would unblock it.

## Inline Fallback

The report role is declarative and may be absent. When it is unavailable, run these steps inline in the calling skill, announce the inline fallback in one line, and keep every rule and gate unchanged.

## References

- `assets/report-template.md` - the one template contract this skill fills: the two-section annual shape with nested sub-objectives and the four-section quarter shape.
- `assets/validate_annual_report.py` - the deterministic structure validator for a rendered annual report.
- `assets/validate_report.py` - the deterministic structure validator for a rendered quarter report.
