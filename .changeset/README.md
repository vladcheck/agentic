# Changesets

Hi and thanks for being interested in this repo.

This repo uses [changesets](https://github.com/changesets/changesets) to version and changelog each skill independently.

## Adding a changeset

If your PR changes a skill's behavior, add a changeset describing it:

```sh
pnpm changeset
```

Select the affected `@vladcheck/skill-*` packages, choose a bump type (patch/minor/major), and write a short summary. Commit the generated file in `.changeset/` with your PR.

## Releasing

When changesets land on `main`, a workflow opens a "chore: version skills" PR that bumps the touched skills' versions and updates their `CHANGELOG.md`. Merging that PR tags the released skills.
