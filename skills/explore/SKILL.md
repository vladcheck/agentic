---
name: explore
description: Use when you need oriented in an unfamiliar codebase or directory: survey the layout, then fan out scout agents to map what matters.
license: MIT
user-invocable: true
metadata:
  deprecated: no
---

## Goal

Build a working map of the current repository: what each important directory holds, what deserves attention, and what can be ignored — before reading code file by file yourself.

## Process

### 1. Survey the layout

Run `tree` (fallback: `ls -la`) on the repository root. If output is huge, cap depth (e.g. `tree -L 3`).

From the listing, mark every top-level directory as **explore** or **skip**.

Always **skip**:
- `.git/`, `.github/` (unless CI workflows are the topic)
- Dependencies: `node_modules/`, `vendor/`, `target/`, `.venv/`
- Build output: `dist/`, `build/`, `out/`, coverage reports
- Generated docs, lockfiles, binary assets

**Explore** everything else, but weight by what the conversation needs. Signals of importance: `src/`, `lib/`, `app/`, `packages/`, `services/`, config at root (`package.json`, `pyproject.toml`, `go.mod`, `pom.xml`), `test/`, `docs/`, `scripts/`, `infra/`, `deploy/`.

Done when: every top-level directory is labeled explore or skip, with at least one explore target.

### 2. Dispatch scouts

Fan out one scout agent per explore directory (batch all in one `tasks[]` call). Read-only agents only — exploration must not modify anything.

Each scout's brief must include:
- The absolute directory path.
- What the agent needs from this folder, derived from the conversation (the feature being built, the bug being chased, the question being answered). Scouting "what's here" without this accent returns trivia; name the concepts, entry points, or data flows to hunt for.
- What to report back, in order of value:
  1. The directory's role in the system (one sentence).
  2. Entry points and main modules (file paths + one-line purpose each).
  3. Anything surprising: unusual structure, dead code, tight coupling to other directories, heavy logic in unexpected files.
  4. For directories tied to the conversation's goal: the specific files most likely to matter next.

Cap each scout's scope: a directory with hundreds of files gets "list top-level structure, then open the 10–20 files that look load-bearing" — not a full read.

### 3. Synthesize

Merge the scouts' reports into one orientation note for yourself:
- A tree or bullet map of the explored directories with their roles.
- The 3–10 files most relevant to the current task, with why.
- Open questions the scouts couldn't answer (point to who could: which directory or file to read next).

Do not paste raw scout output; distill. This note is the map you navigate from — later reads go through it, not back to a full listing.

Done when: every explore directory from step 1 has a role on the map, and the relevance-ranked file list is non-empty.
