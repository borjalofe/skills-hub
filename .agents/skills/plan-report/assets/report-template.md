# Plan report template

One template contract for both planning horizons: `horizon` selects the shape and every rule below stays the same. Fill only approved content, render no section outside the shape of your horizon, and add no free appendix.

## Shapes

| Horizon | Sections, in this order |
| --- | --- |
| `annual-plan` | `## 1. Objectives`, `## 2. Sources` |
| `quarter-plan` | `## 1. Objectives`, `## 2. Weekly actions`, `## 3. Sources`, `## 4. Verbatim block` |

The sources section keeps the same shape and the same presence rule in both horizons; the verbatim block exists only in the quarter shape; the weekly actions section exists only in the quarter shape.

## 1. Objectives

One subsection per objective, in the approved order: between 1 and 5 objectives. Under `annual-plan` each objective carries 1 to 4 sub-objective subsections nested under it.

### `annual-plan` objective and sub-objective shape

#### 1.<n> <Objective title>

The objective carries its title plus three subsections: SMART, goal card and pre-mortem.

##### SMART

- **SMART**: specific, measurable, achievable, relevant, time-bound.

##### Goal card

- **Ambitious goal**: the objective at full strength.
- **Difficulty**: easy | hard | impossible, refined until it forces an assumable change inside the year.
- **Why**: the reason it matters.
- **Feeling hoped for on completion**: what the human expects to feel when the goal is done.

##### Pre-mortem

Imagine the last day of the target year with the goal failed:

- **Internal risks and mitigation**: ...
- **Behavioural risks and mitigation**: ...
- **External risks and mitigation**: ...

#### 1.<n>.<m> <Sub-objective title>

Sub-objective subsections live inside the objectives section, nested under their objective, with the same three subsections: SMART, goal card and pre-mortem.

### `quarter-plan` objective shape

#### 1.<n> <Objective title>

- **Title**: the approved objective title.
- **SMART**: specific, measurable, achievable, relevant, time-bound.
- **Criterion**: the criterion shown when the candidate was proposed.

##### Goal card

- **Ambitious objective**: the objective at full strength.
- **Difficulty**: easy | hard | impossible, refined until it forces an assumable change inside the horizon.
- **Why**: the reason it matters.
- **Expected emotion**: what the human expects to feel when it is achieved.

##### Pre-mortem

Imagine the last day and the objective failed:

- **Internal risks and mitigation**: ...
- **Behavioural risks and mitigation**: ...
- **External risks and mitigation**: ...

## 2. Weekly actions

`quarter-plan` only: one action per complete ISO week whose Monday and Sunday lie inside the quarter, in chronological order.

### ISO week <n> (<YYYY-MM-DD> to <YYYY-MM-DD>)

- **Title**: the weekly action title.
- **SMART**: specific, measurable, achievable, relevant, time-bound.

## 3. Sources

Include this section only when at least one source was used; omit it otherwise.

- **Kind**: annual plan | previous quarter review | own notes | other
- **Title**: the source title.
- **URI**: the URL or local path.

## 4. Verbatim block

`quarter-plan` only: the chosen annual sub-objective block, flagged with its source URI. No other pasted block is allowed.

> Block text.

Source URI: <uri>
