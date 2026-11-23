# Contributing

## Branches

- `main` holds reviewed, passing work only. Nobody pushes to it directly.
- Each team member works on their own branch (for example `Sarmad`), or on a short-lived branch per task: `feature/<name>`, `fix/<name>`, `test/<name>`, `docs/<name>`.

## Commits

Use Conventional Commits: `type(scope): summary`, for example

- `test(cart): add coupon scenarios read from Redis`
- `feat(pages): add HeaderComponent`
- `fix(checkout): wait for confirmation before reading order id`
- `docs: explain data sources`

## Pull requests

1. Push your branch: `git push -u origin <branch>`.
2. On GitHub, open a pull request into `main`. The template asks what changed, the linked issue and how it was tested.
3. Link the issue with `Closes #<number>` so merging closes it.
4. The **UI tests** workflow runs on the pull request. It must pass.
5. At least one teammate reviews and approves.
6. Merge with **Squash and merge**, then delete the branch.

## Issues

- Use the **Bug report** template when a test finds wrong app behaviour.
- Use the **New test case** template to propose a scenario.
- Labels: `bug`, `test-case`, `framework`, `flaky`, `docs`, `good first issue`.
- Track work on the repository's Projects board: To do → In progress → In review → Done.
