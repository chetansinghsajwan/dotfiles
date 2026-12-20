---
name: writing-code
description: Writes, changes, structures and reviews code, and chooses names in it. Use when writing or editing code, adding doc comments, deciding where code or files go, designing which layer owns a responsibility, or naming or renaming variables, functions, types, modules, files, CLI flags, config keys or Taskfile tasks. Language-specific rules are in the writing-python and writing-rust skills.
---

# Writing Code

A repo's own conventions and `docs/style-guide.md` win over this skill. Read them first and match what is already there, including its comment style and its vocabulary.

## Writing comments

- Add a doc comment, or a line comment if the language has no doc comments, to every function, type and module, public or private, and to non-obvious constants.
- Use the language's own doc comment convention (Rust `///`, Python docstrings, JSDoc). Never invent one.
- Say in a doc comment what the item is for and why it exists, in simple language, never what each line does.
- Explain why in a line comment, never what, so it does not restate the code.
- Never write decorative banners or section dividers (`// ── Section ────`). Split the file instead.
- Prefer line comments over block comments.
- Put a blank line between members that each carry a doc comment or attributes (struct fields, enum variants, trait items), and between the logical steps of a function body (setup, the work, the result). A formatter keeps lines tidy but does not add this spacing, so the reader would otherwise get packed blocks.
- Group related constants, such as a tool's exit codes, in one type (an enum or a struct with associated constants), never as loose `const`s.
- Put per-language specifics in `docs/style-guide.md`. This skill holds only the general rules.

## Laying out files

- Arrange code by intention and domain, not by size. Give each concern its own file, even when it is a short piece of code. For example, put a tool's actions in one file and their default keys in another.
- Name a file with one or two words for its concern, such as `binds.rs` for the default bindings. Names inside the file can be fuller (`DefaultBinding`).

## Controlling flow

- Return early instead of using `else`. When a branch ends the function (`return`, `?`, `continue`), put the rest after it, not in an `else` block, which removes indentation and nesting.
- Never treat an invalid or missing input as success. An empty command or an unset setting returns an error the user sees, not an `Ok` that does nothing.
- Never guess a default for what the user must choose (no `vi` when `$EDITOR` is unset). Fail with a message that names the setting.
- Give a tuple or a destructured result its type when the types are not obvious from the line (`let (list, preview): (Rect, Option<Rect>) = ...`), so the reader needs no editor hints.
- Keep one function for one step. Merge a thin wrapper that only forwards (`draw` called only by `render`).
- Put helpers with no tie to a tool's own state (text sniffing, quoting, opening a file) in the shared utils, not in the tool's app file.

## Designing layers and types

- Ask the user which layer or module owns a responsibility when it is unclear, rather than defaulting to the caller.
- Keep one shared component. Never duplicate logic or renderers across tools, and put derived behaviour in the shared layer.
- Give a meaning its own type. A bare `bool`, or a tuple of like types, in a public type, a variant or a return value says nothing at the call site.
- Turn a fact with two states into an enum (`ItemKind::File` or `Folder`, not `is_dir: bool`).
- Turn a pair or more into a struct with named fields (`Move { from, to }`, not `(PathBuf, PathBuf)`). Use named fields in a variant with two or more fields too (`Created { path, kind }`). A private local flag may stay a `bool`.
- Put the type where the fact is made. If `create` knows whether it made a file or a folder, it returns the enum itself, so callers never convert a `bool` into it. Re-export the type for hosts and update any mirror of it in a host.
- Never fail silently. Return the error, panic with the reason when it is a mistake in the code, or at least log it and show the user. This covers `let _ = fallible()`, `.ok()`, `unwrap_or_default()` on a failed read, `Err(_) => {}`, and a `continue` or early `return` on a value the user gave.
- Log a fallback to a default, and show the user a message when the user caused it.
- Treat a missing optional file as no error and an unreadable file as an error. Never treat a failed read as empty and then save over it.
- Ignore an error only in cleanup, closed channels and terminal restore, and say so in a comment.

## Naming code

### Naming principles

- Say what the thing is or does, not how it works. Avoid vague words such as `data`, `info`, `util`, `helper`, `manager`, `handle`, `process` and `thing`.
- Use `i` or `x` only for a loop index or a closure of at most three lines. Give a public or wide-scope item a full descriptive name.
- Use nouns for values and types, verbs for functions and commands, and `is_`, `has_`, `can_` or `should_` for booleans. Name booleans positively (`is_enabled`, not `is_not_disabled`).
- End a count in `_count`, a size in `_size`, a length in `_len`, and a position in `_index` or `_offset`: `page_row_count`, not `page`, and `step_size`, not `step`. A bare noun leaves the reader to guess whether it is a count, a size or a thing.
- Name a function that moves, changes or runs something with a verb phrase and its target: `move_to_top`, `scroll_down`, `select_tab`, not `top`, `down` or `goto`. A bare noun or adjective (`top`, `next`, `up`) reads as a value, not as something that acts.
- Add the noun that fixes the meaning when naming a value with a word that is also a verb (`step`, `page`, `list`, `set`, `open`, `close`): `step_size`, `page_row_count`, `tab_open`.
- Name the members of a family the same way: `move_to_top` and `move_to_bottom`, `tab_open` and `tab_close`, `with_suspended` and `with_overlay`.
- Start the name of a method the framework calls when something happens with `on_`, and name it for the event (`on_event`, `on_tick`, `on_keypress`). Name methods you call yourself with verbs (`run_action`).
- Never call a variant, constant or type `None`, `Some`, `Ok`, `Err`, `Result` or `Error` unless it is that one, so it does not shadow the language.
- Pick one of `get`, `fetch` or `load` and use it everywhere. Keep the same pair for opposites: `add`/`remove`, `start`/`stop`, `open`/`close`.
- Give each word one meaning: never use `Open` for both "keep the popup open" and "open this file", and never give one concept four type names across crates.
- Put the unit or type in the name when the type cannot carry it: `timeout_ms`, `size_bytes`, `path` vs `name`. Prefer a newtype when the language supports it.
- Use no abbreviations except universal ones (`id`, `url`, `http`, `ctx`, `err`) or ones already used across the repo.
- Never repeat the type or the module in the name (`user.user_name`, `config::ConfigStruct`, `IFoo`, `strName`).
- Never encode the implementation in the name: `users`, not `user_list`, and `cache`, not `hash_map_cache`.
- Make the name say so when a function does two things or has a side effect, or split the function.
- Avoid a one-letter name or a common word in a wide scope, because it is hard to grep.

### Choosing case by language

| Language | Values, functions | Types        | Constants                                   | Files            |
| -------- | ----------------- | ------------ | ------------------------------------------- | ---------------- |
| Python   | `snake_case`      | `PascalCase` | `UPPER_SNAKE`                               | `snake_case.py`  |
| Rust     | `snake_case`      | `PascalCase` | `UPPER_SNAKE`                               | `snake_case.rs`  |
| Shell    | `snake_case`      | n/a          | `UPPER_SNAKE` (exported env: `UPPER_SNAKE`) | `kebab-case.sh`  |
| JS, TS   | `camelCase`       | `PascalCase` | `UPPER_SNAKE` or `camelCase`                | `kebab-case.ts`  |
| Nix      | `camelCase`       | n/a          | `camelCase`                                 | `kebab-case.nix` |

- Write CLI flags as `--kebab-case`, long form first, with a short form only for the most common flags.
- Match the format's own convention for config keys (TOML and YAML `snake_case` or `kebab-case`, JSON `camelCase`), and stay consistent within one file.
- Use the standard names for Taskfile tasks (`setup`, `fmt`, `lint`, `test`, `scan`, `check`), then `kebab-case` verbs for the rest.
- Write git branches as `type/short-kebab-description`, with the same types as Conventional Commits.

### Choosing a name

1. State what the thing is or does in one plain sentence.
2. Take the key noun or verb from it. That is the name.
3. Search the repo for the same concept under another name and reuse it.
4. If it needs "and" or "or", split the thing.
5. If no good name comes, the design is unclear. Fix that first.

### Renaming

1. Find every usage: code, docs, tests, config, scripts, generated files, and strings that build the name dynamically.
2. Use the language server or a structural tool where one exists, not a blind find-and-replace.
3. Rename in its own commit, with no behavior change, so the diff is easy to review.
4. For public APIs or user-facing flags and keys, keep the old name as a deprecated alias and say so in the changelog, or mark the commit as breaking.
5. Run `task check` afterward.

### Reviewing names

Check each name against every rule under "Naming principles" and "Choosing case by language", and against the repo's existing word for the same concept. Report one finding per line as `<name>: <rule broken>. Fix: <new name>.`
