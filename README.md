# Knowledge Synthesis

A local community module for preserving lessons from resolved failures. It does not modify or automatically intercept BMad workflows.

The `knowledge-synthesis` skill uses available evidence to propose recovery guidance. The developer can correct or decline the synopsis; no record is written without approval. See [Knowledge Synthesis](docs/knowledge-synthesis.md).

## Local setup

Install the skill from this local module folder using the Skills CLI, then ask `bmad` to run `setup knowledge-synthesis`:

```bash
npx skills add /home/ttyson/Documents/GitHub/knowledge-synthesis/skills/knowledge-synthesis --skill '*'
```

The module's update source points to this local folder. Change it before moving or publishing the module.

## Tests

```bash
uv run --with pytest --with 'pyyaml>=6.0.2,<7' python -m pytest tests
```
