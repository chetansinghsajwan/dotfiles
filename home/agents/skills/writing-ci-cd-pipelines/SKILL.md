---
name: writing-ci-cd-pipelines
description: Writes, changes and reviews CI/CD pipelines (GitHub Actions workflows) and their security settings. Use when adding or editing a workflow, setting up branch protection, or auditing a pipeline.
---

# Writing CI/CD Pipelines

These rules are for GitHub Actions. If a repo already has its own workflow conventions, read them first and follow them. Hooks and CI call Taskfile tasks, never the raw tools, and run them inside the dev env.

## Choosing triggers and jobs

- Run on pushes to main and on pull requests to main.
- Put the checks that give the same result on every platform in one Linux job (`task check`, `task test`).
- Run platform-specific checks on that platform only, for example clippy and tests for OS-specific code on macOS.
- Run a separate scan job (`task scan`). Scanners that read history need `fetch-depth: 0`.
- Do not split one job per tool: each job reinstalls the dev env, and `task check` stays the single source of truth.

## Securing workflows

- Pin every third-party action to a full commit SHA, with the version in a trailing comment.
- Set `permissions: contents: read` at the top of the workflow. Widen it only in the job that needs the extra scope.
- Set `persist-credentials: false` on checkout unless the job pushes.
- Set `timeout-minutes` on every job, and `concurrency` with cancel-in-progress except on main, where a run may be pushing to a cache.
- Never use `pull_request_target` with code from the PR.
- Run jobs that use secrets (for example a binary cache push) on main only, so the token never meets code from a PR.
- Commit lockfiles, including `flake.lock`, so CI builds pinned inputs.

## Configuring repository settings

- Protect main: required status checks, no force-push, no deletion. A solo repo may set `enforce_admins: false` to keep admin direct push, and may skip required reviews.
- Restrict the allowed actions to GitHub-owned ones plus the third-party ones in use, and require SHA pinning.
- Ask before changing a setting, because it applies at once and is outward-facing.

```sh
# Resolve the SHA of an action tag (a tag may be annotated: then follow it with git/tags/<sha>).
gh api repos/<owner>/<repo>/git/ref/tags/<tag> --jq '.object.type, .object.sha'

# Protect main.
gh api -X PUT repos/<owner>/<repo>/branches/main/protection --input protection.json

# Allow selected actions and require SHA pinning.
gh api -X PUT repos/<owner>/<repo>/actions/permissions -F enabled=true -f allowed_actions=selected -F sha_pinning_required=true
gh api -X PUT repos/<owner>/<repo>/actions/permissions/selected-actions -F github_owned_allowed=true -f 'patterns_allowed[]=<owner>/*'
```

`protection.json` holds `required_status_checks` (`strict`, and `contexts` as the job `name:` values), `enforce_admins`, `required_pull_request_reviews: null`, `restrictions: null`, `allow_force_pushes: false` and `allow_deletions: false`.

## Auditing a pipeline

Run actionlint and zizmor (`--offline`), then check the workflows and repo against every rule under "Securing workflows" and "Configuring repository settings". Report findings as numbered points, and ask before fixing settings.
