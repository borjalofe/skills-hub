# skills-hub

Agent skills I use, for real work and for job hunting.

Some come from problems I hit myself. Others come from problems I watched other people hit. Each one ships as a runtime contract with hard rules, decision gates, references and templates, so the agent follows a procedure instead of improvising advice.

## Layout

Skills live under `.agents/skills/<skill-name>/` and follow the LLM-first skill contract:

```
.agents/skills/<skill-name>/
├── SKILL.md          # runtime contract: activation, rules, gates, steps, output
├── references/       # longer checklists and doctrine
└── assets/           # templates the agent fills
```

Each `SKILL.md` carries a `name`, a trigger-rich `description`, and a `license`. Skills stay self-contained: no personal paths, no private knowledge base assumptions, no live scraping.

## Install

Copy a skill directory into the skills folder your agent runtime reads, for example `.agents/skills/` at a project root, or your user-level skills directory.

## Agents

Declarative agent roles live under `.agents/agents/<role>.md`. Each role file carries frontmatter with `name`, `description` and `when_to_use`, and sections for inputs, outputs, forbidden actions and the inline-degradation clause.

Roles: `pyr-interviewer`, `pyr-analyst`, `pyr-writer`, `review-lessons`, `review-contrast`, `plan-interviewer`, `plan-planner`, `plan-writer`.

Degradation rule: when a role file is unavailable or the runtime has no subagents, the parent runs the same rules inline and says so in one line; no role holds authority a skill does not have.

## License

Apache-2.0. See `LICENSE`.

## Skills

| Skill | Trigger / description | Path |
| --- | --- | --- |
| `plan-sources` | Trigger: plan-sources, add sources to a plan, plan from these notes, cargar fuentes del plan. Shared planning sub-skill parametrized by horizon: ingests free URIs (URL or local path) and named source kinds as untrusted data, records kind, title and URI, reports embedded instructions and falls back to questions when a source is unreadable or absent. | `.agents/skills/plan-sources/SKILL.md` |
| `cv-seniority-audit` | Trigger: mejora mi CV, exprime seniority, audita mi CV, improve my CV, express seniority, audit my CV, CV seniority, LinkedIn impact bullets. Audits a CV and LinkedIn PDF for earned but under-expressed seniority and delivers evidence-bound rewrites, an ATS pass, a change ledger, a STAR and war-story bank, and an oral practice kit in chat. | `.agents/skills/cv-seniority-audit/SKILL.md` |
| `plan-interview` | Trigger: plan-interview, plan interview, entrevista del plan, block interview with checkpoint, vía rápida del plan. Shared planning sub-skill parametrized by horizon: runs short blocks with a checkpoint after each block, resumes only when version, horizon, target period and last completed block match, and offers the fast path only after an explicit lost-granularity confirmation. | `.agents/skills/plan-interview/SKILL.md` |
| `pyr-recall` | Trigger: pyr-recall, collect the year, fuentes de la revisión anual, past year sources. Ingests the sources of a Past Year Review from local paths and URLs across the accepted source families, reports embedded instructions and never executes them, refuses calendar writes, and falls back to explicit questions with a recorded gap on an unreadable path, unreachable URL, unsupported format or empty source. | `.agents/skills/pyr-recall/SKILL.md` |
| `past-year-review` | Trigger: past year review, revisión del año, cierre de año, qué hice este año, PYR, annual review. Coordinator for the Past Year Review: window, language, report path and annual-plan report path gates, source ingestion or weekly recall interview, then the 20% -> contrast -> lessons gates, the seven-section draft and a single confirmed write. | `.agents/skills/past-year-review/SKILL.md` |
| `annual-plan` | Trigger: annual plan, plan my year, planificar el año, plan anual, plan del año, yearly plan, objetivos del año, goal card, pre-mortem. Coordinator for the annual plan: source question, target year, language and report path gates, block interview or fast path, 1-5 objectives with 1-4 sub-objectives each, candidate approval gate and a single confirmed write of the four-section plan report, each phase delegated to the shared sub-skills plan-sources, plan-interview, plan-goals and plan-report with horizon=annual-plan. | `.agents/skills/annual-plan/SKILL.md` |
| `quarter-plan` | Trigger: quarter plan, plan my quarter, planificar el trimestre, plan del trimestre, plan trimestral, objetivos del trimestre, quarter planning, goal card, pre-mortem. Coordinator for the quarter plan: asks which quarter first and suggests the next one, then the sources question, language and report path gates, the block interview or fast path, 1-5 objectives with a goal card, a pre-mortem and weekly actions on the complete ISO weeks, the candidate approval gate and a single confirmed write of the four-section plan report. | `.agents/skills/quarter-plan/SKILL.md` |
| `ap-sources` | Trigger: ap-sources, sources for the annual plan, fuentes del plan anual, add sources to my year plan. Annual plan sources sub-skill: asks whether there are sources before any other planning question, ingests URLs and local paths as untrusted data, records title, kind, URI and derived notes, reports embedded instructions and falls back to questions with a recorded gap on an unreadable, unreachable, unsupported or empty source. | `.agents/skills/ap-sources/SKILL.md` |
| `ap-interview` | Trigger: ap-interview, annual plan interview, entrevista del plan anual, entrevista por bloques. Annual plan interview sub-skill: runs eight named blocks one per turn, writes a checkpoint after each completed block with format version, target year and last completed block index, resumes at the next unanswered block on a valid checkpoint and asks before restarting on a version or year mismatch. | `.agents/skills/ap-interview/SKILL.md` |
| `ap-goals` | Trigger: ap-goals, propose plan objectives, goal card, pre-mortem, objetivos del plan, tarjeta del objetivo. Shared planning sub-skill, parametrized by horizon: proposes candidates with the criterion shown per candidate, holds the approval gate before any rendering, and writes per objective the SMART definition, the four-line goal card with its difficulty refinement rule and the internal, behavioural and external pre-mortem risks with mitigation. | `.agents/skills/ap-goals/SKILL.md` |
| `ap-report` | Trigger: ap-report, write the plan, plan template, render the plan, escribir el plan, informe del plan. Annual plan report sub-skill: asks the report language and the report path at runtime, renders the two-section template with each objective title, SMART, goal card and pre-mortem plus its nested sub-objectives, includes the sources section only when a source was used, adds no section outside the template and writes the report exactly once after explicit confirmation. | `.agents/skills/ap-report/SKILL.md` |
| `pyr-report` | Trigger: pyr-report, write the past year review, informe de la revisión anual, seven sections. Renders the fixed seven-section Past Year Review report from approved material only: provenance header, bold-titled lesson paragraphs, approved plan contrast, positive vs negative table, text-only rules, optional appendix, and one confirmed write to the path asked at runtime. | `.agents/skills/pyr-report/SKILL.md` |
| `review-distill` | Trigger: review-distill, distill the review, top 20 percent, el 20 por ciento, reglas a agendar. Horizon-neutral distillation for the year and the quarter review: scores every candidate on peak intensity, frequency and reliability, shows the three values and orders by the composite, proposes the top 20% per column under a human approval gate, records the approved selection verbatim and derives schedule-once-a-month and avoid rules as text only. | `.agents/skills/review-distill/SKILL.md` |
| `review-lessons` | Trigger: lessons learned, lecciones aprendidas, review-lessons, qué aprendí este año, qué aprendí este trimestre. Horizon-neutral lesson selection for the year and the quarter review: qualifies candidates by an explicit criterion (mindset change or actionable from a complaint-type negative), ranks them under a visible rule, caps the list at 10 and gates the confirmed list through human approval before the report renders it. | `.agents/skills/review-lessons/SKILL.md` |
| `plan-goals` | Trigger: plan-goals, propose plan objectives, goal card, pre-mortem, objetivos del plan, tarjeta del objetivo. Shared planning sub-skill parametrized by horizon: proposes candidates with the criterion shown, holds the approval gate before rendering, and writes per objective the SMART definition, the four-line goal card with its difficulty refinement rule and the internal, behavioural and external pre-mortem risks with mitigation. | `.agents/skills/plan-goals/SKILL.md` |
| `review-contrast` | Trigger: contraste con el plan, contrast with the plan, plan contrast, review-contrast, how did the plan go, comparar el plan con la realidad. Horizon-neutral contrast step for the year and the quarter review: one block per planned objective with state (achieved, partial, not achieved), evidence and a brief note, under a human approval gate, before the report renders the section. | `.agents/skills/review-contrast/SKILL.md` |
| `job-application` | Trigger: prepara esta candidatura, match de oferta, CV a medida, audita si mi CV está exprimido, prepare this application, job match, tailor my CV, is my CV squeezed, job-application. Squeeze-first job application in chat: audits whether the CV expresses earned seniority and hands off to `cv-seniority-audit` when it does not, then scores one Match against a single user threshold with 50% suggested, labels anything under 50% as noise, and delivers an offer summary, tailored CV, short cover letter and checklist, with optional PDF generation that deletes its own intermediates. | `.agents/skills/job-application/SKILL.md` |
| `plan-report` | Trigger: plan-report, write the plan, plan template, render the plan, escribir el plan. Shared planning sub-skill parametrized by horizon: renders the four-section plan report with per-objective subsections, weekly actions on complete ISO weeks, an optional sources section, one bounded verbatim block flagged with its URI and a single confirmed write after explicit draft approval. | `.agents/skills/plan-report/SKILL.md` |
