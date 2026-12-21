---
title: "Knowledge Synthesis"
description: Preserve an approved lesson from a resolved failure.
---

Use `knowledge-synthesis` after fixing a failure to turn the available evidence into recovery guidance for a future developer.

The skill examines the current conversation and relevant evidence you provide, such as a blocked-run report, code changes, and test results. It asks for missing facts and presents a synopsis for your review. You can decline to retain it, correct it, or approve it for saving.

Approved records are saved under `.bmad/knowledge-synthesis/`. Review the synopsis for sensitive information before approving it. You decide whether the record is reusable; saved guidance is not automatically injected into later workflows.

This is a manually invoked skill. It does not modify existing workflows, automatically intercept failures, or prompt during an unattended run. After an unattended build reports `blocked`, fix the issue and invoke the skill if you want to preserve what you learned.
