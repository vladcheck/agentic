# Skills

## Reference

| Skill                             | Domain/Tooling | Deprecated (y/n) | Provider Scope |
| :-------------------------------- | -------------- | :--------------: | -------------- |
| deepseek-reasoning-tier-clarifier | agents         |        No        | DeepSeek       |
| find-alternatives                 | tooling        |        No        | Any            |
| git-rebuild-branch                | git            |        No        | Any            |
| git-sequential                    | git            |        No        | Any            |
| opsx-spec-validate                | openspec       |        No        | Any            |
| paretto-principle                 | learning       |        No        | Any            |
| professor-pitch-section           | learning       |        No        | Any            |
| solid                             | system design  |        No        | Any            |

## Versioning

Each skill is its own pnpm workspace package (`@vladcheck/skill-<name>`) and is versioned independently, starting at `0.1.0`. To ship a change, add a changeset with `pnpm changeset` and commit the generated file. On merge to `main`, a workflow opens a version PR that bumps the touched skills' `package.json` and writes their `CHANGELOG.md`; merging it tags the release. A pre-commit hook enforces this flow: every changed skill needs its own changeset, and each changeset may bump exactly one skill.
