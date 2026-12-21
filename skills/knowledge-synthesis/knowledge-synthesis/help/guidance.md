---
title: "Knowledge Synthesis"
when: "Preserve a lesson from a resolved failure"
tags: [recovery, knowledge, human-review]
---

# Knowledge Synthesis

Invoke `knowledge-synthesis` after fixing a failure to review a proposed recovery record. It uses available conversation and project evidence, asks about missing details, and writes only after the developer approves the synopsis.

The skill is manual: it does not intercept errors, retry operations, prompt during unattended work, or automatically apply saved guidance. Records are stored under `.bmad/knowledge-synthesis/` in the project by default.
