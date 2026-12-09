---
name: question-brainstorm
description: Use when asked to stress-test a doc or design: grillers brainstorm a maximal pile of refining questions and edge cases; user's answers become edits.
license: MIT
user-invocable: true
metadata:
  deprecated: no
---

## Goal

Stress-test an artifact (glossary, ADR, design doc, spec, data model) by fanning out independent grillers that produce a maximal pile of refining questions and edge cases — a grilling session without immediate answers. The user then answers by number, any subset, any depth, and every answer lands as a concrete edit to the artifact.

## When to Use

- User asks to "brainstorm questions", "stress-test", "poke holes in", or wants "a pile of questions and edge cases"
- A grilling session where the user answers asynchronously instead of round by round

Not for: getting answers or recommendations — grillers produce questions only. For answered rounds in a live dialogue, grill the user directly instead.

## Process

### 1. Pick lenses

Read the target artifact(s). Split the surface into 2–5 distinct lenses. For a domain model, one proven split: lifecycle/mechanics; identity/social surface; data contract/integrity; product scope/future pressure. Adapt to the artifact: overlap between lenses is acceptable (dedupe at merge); gaps are not.

Done when: every part of the artifact is claimed by exactly one lens, and each lens names its concrete concerns.

### 2. Fan out grillers

One subagent per lens, all in one `tasks[]` batch, high effort. Each brief must contain:

- Absolute paths of the artifact files to read.
- The settled context condensed to one paragraph — grillers read the docs cold, and the brief prevents re-litigating settled decisions.
- The lens and its concrete concerns.
- The griller rules:
  - Questions only. NO answers, NO recommendations.
  - Quantity over polish — broad and hyper-specific both welcome; hard limit: 20 questions per griller, spend the budget on the sharpest questions the lens allows.
  - Each question self-contained: answerable by the artifact owner without re-reading the docs.
  - Read-only: do not edit anything.
  - No narration, tool calls only, one final report.

Done when: all grillers are dispatched.

### 3. Merge into one numbered pile

Read all reports, dedupe overlaps, renumber sequentially 1..N with the numbering continuous across themes, and group by theme.

Done when: one numbered, grouped list exists.

### 4. Hand the pile to the user

Present the grouped list. The user answers inline by number — any subset, any depth; "defer until X" is a valid answer; silence parks a question.

Done when: the user has answered what they want answered.

### 5. Fold answers into the artifact

For each answered number, apply the answer per the artifact's own conventions:

- Resolved terms and behaviors → edit or add definitions (e.g. glossary entries).
- Hard-to-reverse, surprising, or real-trade-off decisions → extend the relevant ADR or create one.
- "Defer until X" → record the deferral with its trigger next to its siblings, so it reads as deliberate, not forgotten.

Unanswered numbers stay parked: list them at the end so nothing silently evaporates.

Done when: every answered number produced an edit or an explicit park note, and the artifact's own validation (lint script, linter) ran green.
