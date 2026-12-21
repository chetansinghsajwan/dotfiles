---
name: managing-dev-environments
description: Writes, updates and reviews the dev environment of a repo (nix flakes, devbox or devcontainer), including the manager choice, the tool list, the lockfile and the Nix tools (alejandra, statix, deadnix, nix flake check). Use when a repo has no dev environment, when adding, changing, upgrading or reviewing one, or when writing Nix code. Tasks, hooks and CI are in AGENTS.md and the writing-ci-cd-pipelines skill.
---

# Managing Dev Environments

If a repo already has a dev env manager, keep it and follow its conventions.

## Choosing the manager

- Keep one dev env manager per repo. Never add a second one beside an existing one.
- Pick the first that fits, in this order:
  1. nix flakes.
  2. devbox by jetify, when the team is not on Nix.
  3. devcontainer, when the repo must run in Codespaces.
- Use the dev env wherever dev tools are needed, including CI/CD, so a developer and the pipeline run the same tool versions.

## Writing a dev env

claude: what's this?

- Put in it every tool the Taskfile, the git hooks and CI call, and nothing else.
- Add the formatter and linter of each language the repo uses.
- Commit the lockfile (`flake.lock`, `devbox.lock`), so every machine gets the same versions.
- With Nix, use flakes, format with alejandra, lint with statix and deadnix, and test with `nix flake check`.

## Updating a dev env

- Add a tool to the dev env in the same change that first calls it from a task, hook or pipeline.
- Remove a tool when the last call to it goes, and remove the tools of a language the repo no longer uses.
- Update the lockfile in a commit of its own, then run `task check` and `task test` inside the updated env.
- Never change the manager of a repo unless asked.

## Reviewing a dev env

Report findings as numbered points and fix nothing without asking. Check that:

1. The repo has exactly one dev env manager, the highest one in the priority above that fits.
2. The lockfile is committed and not out of date with the manifest.
3. Every tool a task, hook or pipeline calls is in the dev env, and no tool in it is unused.
4. No dev tool exists for a language the repo does not use.
5. Tasks, hooks and CI run inside the dev env, never against tools installed on the host.
