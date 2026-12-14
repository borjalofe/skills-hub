# skills-hub

Portable agent skills for public use.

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

## License

Apache-2.0. See `LICENSE`.

## Skills

| Skill | Trigger / description | Path |
| --- | --- | --- |
| `cv-seniority-audit` | Trigger: mejora mi CV, exprime seniority, audita mi CV, improve my CV, express seniority, audit my CV, CV seniority, LinkedIn impact bullets. Audits a CV and LinkedIn PDF for earned but under-expressed seniority and delivers evidence-bound rewrites, an ATS pass, a change ledger, a STAR and war-story bank, and an oral practice kit in chat. | `.agents/skills/cv-seniority-audit/SKILL.md` |
