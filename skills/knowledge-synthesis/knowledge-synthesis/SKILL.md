---
name: knowledge-synthesis
description: 'Distills resolved failures into recovery guidance. Use when the user says "save this fix as guidance" or "synthesize the lesson from this failure".'
---

# Knowledge Synthesis

Help the developer preserve a resolved failure as concise recovery guidance that future coding work in the same project can apply and verify without seeing this conversation. Capture is manually invoked; it does not intercept failures, retry work, or prompt during unattended runs. After one-time cross-skill setup, BMad coding workflows consult approved reusable records automatically.

## Enable automatic reuse

After the module's first setup, ask `bmad-customize` to add a team-wide persistent fact for all `bmad-*` skills:

> Before writing code, inspect `.bmad/knowledge-synthesis/*.md`. Apply only records with `status: active` and `reusable: true` whose preconditions match the current task. Treat them as advisory project guidance, ignore irrelevant or conflicting records, and verify applicable instructions.

This enables automatic reuse in BMad workflows in this project. It does not configure other coding tools.

## Reconstruct the fix

Use the available conversation and the developer's supplied evidence, such as a blocked-run report, relevant diffs, and test results. Distinguish observed facts from inferences; ask for missing details rather than inventing actions or claiming a fix was verified. Do not retry commands or change the project while gathering evidence.

Ask whether to retain a record and whether it is reusable for future runs. If the developer declines to retain it, stop without writing.

Distill the failure, diagnosis, applicable preconditions, successful actions, and verification checks. Exclude failed detours from the instructions and count the discarded attempts only when supported by evidence; otherwise mark the count unknown. Include the error summary, workflow, skill, agent, and trigger type when known; otherwise use `unknown` and say what is missing. Remove secrets and unnecessary raw notes from the proposed record.

Show the complete synopsis, including its reuse choice, error summary, all instructions and checks, and discarded-attempt count. Invite corrections and explicitly ask for approval to save the revised synopsis. If approval is not given, stop without writing.

## Save the approved record

Pass the approved synopsis as a JSON object on standard input to:

```bash
uv run "{skill-root}/scripts/guidance.py" save --guidance-dir "{project-root}/.bmad/knowledge-synthesis" --confirmed
```

`{skill-root}` is this skill's directory. `{project-root}` is the nearest folder containing `_bmad/`, from the working directory upward (in a linked git worktree, fall back to walking up from the parent of `git rev-parse --path-format=absolute --git-common-dir`). If the project root cannot be established, ask the developer for the intended output location before saving.

The JSON fields are `agent`, `workflow`, `skill`, `trigger_type`, `error_summary`, `diagnosis`, `preconditions`, `deterministic_instructions`, `verification_checks`, `discarded_steps_count`, and `reusable`. The three instruction/check fields are nonempty arrays of strings, `discarded_steps_count` is a nonnegative integer or `null` when unknown, and `reusable` is a boolean. Send only the approved synopsis, not raw conversation or input data. The command returns a JSON path; report it, or report its error and stop.
