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
