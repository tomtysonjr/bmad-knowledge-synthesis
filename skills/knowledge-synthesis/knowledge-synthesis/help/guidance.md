---
title: "Knowledge Synthesis"
when: "Preserve a lesson from a resolved failure"
tags: [recovery, knowledge, human-review]
---

# Knowledge Synthesis

Invoke `knowledge-synthesis` after fixing a failure to review a proposed recovery record. It uses available conversation and project evidence, asks about missing details, and writes only after the developer approves the synopsis.

After one-time setup of a team-wide `bmad-customize` persistent fact, BMad coding workflows automatically consult `.bmad/knowledge-synthesis/` and apply only active, reusable records with matching preconditions. Capture remains manual; the skill does not intercept errors, retry operations, or prompt during unattended work. Other coding tools need their own project-instruction integration.
