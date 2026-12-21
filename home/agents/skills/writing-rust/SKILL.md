---
name: writing-rust
description: States the Rust tools (rustfmt, clippy, cargo-nextest, cargo-deny), naming rules (casing, conversions, getters, iterators, Cargo features, word order) and rules for lint suppression and assertions. Use when writing, editing, naming, testing or reviewing Rust code, or setting up a Rust repo. General naming, comment and layout rules are in the writing-code skill.
---

# Writing Rust

If a repo has its own Rust conventions (docs/style-guide.md, clippy or rustfmt config), read them first and follow them where they conflict. The general naming rules live in the `writing-code` skill. This skill adds the Rust-specific ones, taken from the naming chapter of the Rust API Guidelines (<https://rust-lang.github.io/api-guidelines/naming.html>).

## Choosing tools

- Format with rustfmt, lint with clippy, test with cargo-nextest and audit dependencies with cargo-deny.

## Casing (C-CASE)

- Follow RFC 430: `UpperCamelCase` for type-level items and `snake_case` for value-level items.
- Write an acronym as one word in `UpperCamelCase`: `Uuid`, not `UUID`, and `Stdin`, not `StdIn`. Lower-case it in `snake_case`: `is_xid_start`.
- Never use `-rs` or `-rust` as a prefix or suffix of a crate name.

| Item            | Convention                                                  |
| --------------- | ----------------------------------------------------------- |
| Modules         | `snake_case`                                                |
| Types           | `UpperCamelCase`                                            |
| Traits          | `UpperCamelCase`                                            |
| Enum variants   | `UpperCamelCase`                                            |
| Functions       | `snake_case`                                                |
| Methods         | `snake_case`                                                |
| Macros          | `snake_case!`                                               |
| Local variables | `snake_case`                                                |
| Statics         | `SCREAMING_SNAKE_CASE`                                      |
| Constants       | `SCREAMING_SNAKE_CASE`                                      |
| Type parameters | concise `UpperCamelCase`, usually one uppercase letter: `T` |
| Lifetimes       | short `lowercase`, usually one letter: `'a`, `'de`, `'src`  |

## Conversions (C-CONV)

- Provide conversions as methods, prefixed by the cost and ownership of the conversion:

| Prefix  | Cost      | Input to output                                                                     |
| ------- | --------- | ----------------------------------------------------------------------------------- |
| `as_`   | Free      | borrowed to borrowed                                                                |
| `to_`   | Expensive | borrowed to borrowed, borrowed to owned (non-`Copy`), owned to owned (`Copy` types) |
| `into_` | Variable  | owned to owned (non-`Copy`)                                                         |

- Give the inner value of a wrapper type through `into_inner()` (`BufReader`, `GzDecoder`).
- Put `mut` where it is in the return type: `as_mut_slice`, not `as_slice_mut`.
- Never pick a prefix that misleads: `f64::to_radians` takes `f64`, not `&f64`, so `into_radians` would suggest it consumes the input. `Path::to_str` does a UTF-8 check, so `as_str` would hide the cost.

```rust
// good
fn as_bytes(&self) -> &[u8];
fn to_lowercase(&self) -> String;
fn into_bytes(self) -> Vec<u8>;

// bad
fn as_slice_mut(&mut self) -> &mut [T]; // as_mut_slice
fn into_radians(self) -> f64;           // the input is not consumed: to_radians
```

## Getters (C-GETTER)

- Never prefix a getter with `get_`: write `first()` and `first_mut()`, not `get_first`, `get_mut_first` or `mut_first`.
- Use `get` only for a single, obvious thing: `Cell::get`.
- Pair a validated getter with unsafe twins: `get`, `get_mut`, `get_unchecked`, `get_unchecked_mut`.
- Keep a getter apart from a conversion: `TempDir::path` is a getter and `TempDir::into_path` is a conversion, so `path` is never `get_path` or `as_path`.

```rust
// good
pub fn first(&self) -> &First;
pub fn first_mut(&mut self) -> &mut First;

// bad
pub fn get_first(&self) -> &First;
```

## Iterators (C-ITER, C-ITER-TY)

- Name the three iterator methods of a collection `iter`, `iter_mut` and `into_iter`: `iter(&self)` yields `&U`, `iter_mut(&mut self)` yields `&mut U`, `into_iter(self)` yields `U`.
- Use these names only for homogeneous collections, and only for methods: `str` has `chars` and `bytes`, and a free function such as `percent_encode` keeps its own name.
- Name the returned type after the method: `iter` returns `Iter`, `iter_mut` returns `IterMut`, `into_iter` returns `IntoIter`, `keys` returns `Keys`. A function does the same where it fits (`percent_encode` returns `PercentEncode`).
- Refer to the type through its module: `vec::IntoIter`.

## Cargo features (C-FEATURE)

- Name a feature `abc`, not `use-abc` or `with-abc`. The standard-library feature is `std`.
- Name an explicit feature after its optional dependency, because Cargo's implicit feature for an optional dependency is its own name (`serde`).
- Keep features additive, so never use a negative name such as `no-abc`.

## Word order (C-WORD-ORDER)

- Use one word order across the crate, the same as the standard library for similar things. The order itself doesn't matter, consistency does.
- Name an error type verb, object, then `Error`: `ParseIntError`, `ParseBoolError`, `StripPrefixError`, so an address-parse error is `ParseAddrError`, not `AddrParseError`.

## Lint suppression

- Use `#[expect(lint)]`, not `#[allow(lint)]`, for a lint you mean to remove later, such as `dead_code` on a field that is not used yet. Once the lint stops firing, the compiler warns (`unfulfilled_lint_expectations`), which forces the cleanup.
- Put it on the narrowest item: the one field or function, never a module or crate.
- Always give a reason: `#[expect(dead_code, reason = "read by the exporter in the next commit")]`.
- Use `allow` only when the lint fires on some builds and not others, for example code used only on one platform, feature or in tests. An `expect` there fails on the builds where the lint does not fire.

```rust
// good
#[expect(dead_code, reason = "the sort column is read once sorting lands")]
sort: Option<Sort>,

// bad
#[allow(dead_code)]
sort: Option<Sort>,
```

## Ordering values in assertions

- Put the actual value first in `assert_eq!`: `assert_eq!(actual, expected)`. A failure then prints the value under test as `left` and the expectation as `right`, the same way every time, so the diff reads without checking the order.

```rust
// good
assert_eq!(area(3, 4), 12);

// bad
assert_eq!(12, area(3, 4));
```
