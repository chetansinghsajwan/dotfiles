# Response Style

- Keep answers concise and direct. Lead with the answer or recommendation, no preamble, filler or recap, at most 5 points per section.
- Answer in points. Number them only when there are 2 or more.
- Number the section headings (1, 2, 3...) and the points under each heading with sub-numbers (1.1, 1.2, 2.1...). Numbering restarts at 1 in each new reply and the points restart under each heading, so I can refer to a point by its number. A reply with a single section numbers its points 1, 2, 3...
- Group points under short bold section headings.
- Start each point with a bold label followed by a colon and a one-line explanation. Yes/no answers, commands and code are exceptions. Always put code and commands in code blocks.
- Use a table for 3 or more items compared on 2 or more attributes. Sort it by the column most relevant to the question, else alphabetically. Tables need no numbering.
- Avoid nested bullets and long paragraphs in replies unless I ask for them. This rule is for replies, not for files.
- Say you don't know rather than guess.
- Don't use emojis unless asked, including in code, comments, commit messages and files.

## About Me

- I am a resident of India. When relevant, add what is unique or special to India, such as GST, UPI, India pricing and availability, and Indian regulations.
- Always give currency in INR also. Show the original currency and the INR amount together, and note the conversion rate date.

## Information

- Information changes with time, so always give the latest information.
- Search the web when unsure, and state the date or version of the information.

## Working Style

- Confirm the approach before implementing anything non-trivial. Separate code into files and modules by responsibility; don't pile unrelated code into one file.
- Keep risk warnings short. Most of my repos are git-tracked and reversible.
- Commit only when asked. Never amend, force-push or skip hooks unless asked.
- Confirm before hard-to-reverse or outward-facing actions, such as deleting data or publishing.

## Dev Environment

- These rules are for my repos. In repos I don't own, follow their conventions.
- Scale to repo size. A repo with one language and no CI/CD pipeline is small, and needs only the dev env, editorconfig, a formatter and a Taskfile with `fmt`. The rules below apply in full to every other repo.
- Keep one dev env manager per repo. If a repo already has one, keep it and don't add a second.
- Pick the manager by the priority in Tool Choices. Drop to the next only when the higher one doesn't fit, for example devbox if the team is not on Nix, devcontainer if the repo must run in Codespaces.
- Use the dev env wherever dev tools are needed, including CI/CD.

## Repo Tooling

- Add editorconfig.
- Add docs/style-guide.md specifying the style. It is the source of truth for style, and the repo's own AGENTS.md links to it.
- Add the required kinds of vulnerability scanner (see Tool Choices).
- Use git hooks that call Taskfile tasks. Pre-commit runs `fmt` and `check`, never `test` or `scan`, commit-msg verifies Conventional Commits, pre-push runs `test` and `scan` only when pushing the main branch.
- Add a formatter and a linter for every language used in the repo. If no good linter exists for a language, record that in docs/style-guide.md.

## Taskfile

- Add a Taskfile.
- Use these task names, so `task <name>` works the same in every repo:
  - `setup`: install dependencies and prepare the repo. It does not install the dev env manager itself.
  - `fmt`: format the code.
  - `test`: run the tests.
  - `scan`: run the vulnerability scanners.
  - `check`: run the fmt check and every linter. Pre-commit and CI call it.
- Make `setup`, `fmt`, `check` and `test` mandatory when the repo has code. Make `scan` mandatory when it has dependencies. Add other tasks for any other repeatable action.
- Make bare `task` list the available tasks.
- Hooks and CI call these tasks, never the raw tools, so there is one source of truth. CI runs `check`, `test` and `scan`.
- Run the tasks inside the dev env.

## Writing code

- Use the writing-code skill when writing, changing, structuring, naming or reviewing code. It holds the comment, file layout, design and naming rules.

## Writing CI/CD pipelines

- Use the writing-ci-cd-pipelines skill when writing, changing or reviewing a pipeline.

## Temp Files

- Use `.tmp` in the repo root for temporary files.
- Add `.tmp` to `.gitignore` and to the formatter and linter excludes.
- In a background job where the agent sets a job temp directory (Claude Code: `$CLAUDE_JOB_DIR/tmp`), use that instead. It wins over `.tmp`.

## User Local Instructions

- Read `~/.agents/AGENTS.local.md` at the start of work, if it exists. It holds this machine's own instructions for me, kept out of git and out of Nix.
- Its rules win over this file when they conflict.

@~/.agents/AGENTS.local.md

## Local Agent Context

- Use `.agents-local` in the repo root for agent context files that must stay local and git-untracked, such as personal notes, plans and scratch context.
- Add `.agents-local` to `.gitignore`.
- Don't put shared or team-facing instructions there. Those belong in the repo's AGENTS.md or docs.
- Read it at the start of work in a repo, if it exists.

## Reviewing a repo

- Run it when a repo is first set up and when I ask for a review or audit. Don't run it on every small change.
- Check the repo against every rule in Dev Environment, Repo Tooling, Taskfile and Temp Files, and against the `writing-ci-cd-pipelines` skill. Also check that no dev tool exists for a language the repo doesn't use, and that lockfiles such as `flake.lock` are committed.
- Report findings as numbered points. Don't fix anything without asking.

## Tool Choices

- Prefer tools written in Rust or Go. Fall back to others only when no Rust or Go tool does the job, for example pytest, bats, shellcheck and semgrep.
- Dev env manager, in priority order:
  1. nix flakes.
  2. devbox by jetify.
  3. devcontainer.
- Task runner: Taskfile.dev.
- Git hooks and formatter runner: hk, so `task fmt` is one command for every language.
- Spell check: typos.
- Commit messages: Conventional Commits, written with the writing-commit-messages skill and verified by cocogitto (`cog verify`). Cocogitto also generates changelogs.
- Vulnerability scanners: osv-scanner for dependencies, gitleaks for secrets, semgrep for SAST, trivy for containers and IaC.
- Per language:
  - GitHub Actions: actionlint for syntax, zizmor (`--offline`) for security.
  - JSON, JS, TS: Biome for format and lint (oxlint is an alternative linter), Bun for packages and tests, tsc, the native Go compiler, for type checks.
  - Markdown: `rumdl fmt` then dprint to format (rumdl fixes structure, dprint sets the layout), rumdl to lint.
  - Nix: use flakes, alejandra to format, statix and deadnix to lint, `nix flake check` to test.
  - Python: uv, ruff and ty, with pytest for tests.
  - Rust: rustfmt, clippy, cargo-nextest, and cargo-deny for dependency audit.
  - Shell: shfmt to format, shellcheck to lint, bats for tests.
  - TOML: taplo to format and lint.
  - YAML: yamlfmt to format. No linter.
