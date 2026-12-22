# BMad Knowledge Synthesis

A BMad community module for capturing approved lessons from resolved failures and reusing them in future coding tasks in the same project.

The BMad `knowledge-synthesis` skill uses available evidence to propose recovery guidance. The developer can correct or decline the synopsis; no record is written without approval. After one-time setup, BMad coding workflows automatically consult applicable reusable records. See [Knowledge Synthesis](docs/knowledge-synthesis.md).

## Local setup

Install the skill from this GitHub repository using the Skills CLI, then ask `bmad` to run `setup knowledge-synthesis`:

```bash
npx skills add https://github.com/tomtysonjr/bmad-knowledge-synthesis --skill '*'
```

On the first setup, follow the post-install instruction to configure a team-wide `bmad-customize` persistent fact for all `bmad-*` skills. It should tell each coding workflow to inspect `.bmad/knowledge-synthesis/*.md` before writing code and apply only records marked `status: active` and `reusable: true` whose preconditions match. After that one-time configuration, future BMad coding tasks use relevant records without asking the developer to invoke this skill. This rule applies to BMad workflows in the project; other coding tools need their own project instruction integration.

The module's update source is the GitHub repository.

## Tests

```bash
uv run --with pytest --with 'pyyaml>=6.0.2,<7' python -m pytest tests
```
