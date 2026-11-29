---
name: rust
description: Rust naming rules (casing, conversions, getters, iterators, Cargo features, word order). Use when writing, editing, naming or reviewing Rust code.
---

# Rust

If a repo has its own Rust conventions (docs/style-guide.md, clippy or rustfmt config), read them first and follow them where they conflict. The general naming rules live in the `coding` skill. This skill adds the Rust-specific ones, taken from the naming chapter of the Rust API Guidelines (<https://rust-lang.github.io/api-guidelines/naming.html>).

## Casing (C-CASE)

- **Follow RFC 430:** `UpperCamelCase` for type-level items, `snake_case` for value-level items.
- **Acronyms are one word in `UpperCamelCase`:** `Uuid`, not `UUID`. `Stdin`, not `StdIn`. In `snake_case` they are lower-cased: `is_xid_start`.
- **Crate names:** don't use `-rs` or `-rust` as a prefix or suffix.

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

- **Provide conversions as methods** prefixed by the cost and ownership of the conversion:

| Prefix  | Cost      | Takes to gives                                                                      |
| ------- | --------- | ----------------------------------------------------------------------------------- |
| `as_`   | Free      | borrowed to borrowed                                                                |
| `to_`   | Expensive | borrowed to borrowed, borrowed to owned (non-`Copy`), owned to owned (`Copy` types) |
| `into_` | Variable  | owned to owned (non-`Copy`)                                                         |

- **Wrapper access:** a wrapper type gives its inner value through `into_inner()` (`BufReader`, `GzDecoder`).
- **`mut` goes where it is in the return type:** `as_mut_slice`, not `as_slice_mut`.
- **Don't pick a prefix that misleads:** `f64::to_radians` takes `f64`, not `&f64`, so `into_radians` would suggest it consumes the input. `Path::to_str` does a UTF-8 check, so `as_str` would hide the cost.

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

- **No `get_` prefix:** `first()` and `first_mut()`, not `get_first`, `get_mut_first` or `mut_first`.
- **`get` only for a single, obvious thing:** `Cell::get`.
- **Validated getters get unsafe twins:** `get`, `get_mut`, `get_unchecked`, `get_unchecked_mut`.
- **A getter is not a conversion:** `TempDir::path` is a getter and `TempDir::into_path` is a conversion, so `path` is never `get_path` or `as_path`.

```rust
// good
pub fn first(&self) -> &First;
pub fn first_mut(&mut self) -> &mut First;

// bad
pub fn get_first(&self) -> &First;
```

## Iterators (C-ITER, C-ITER-TY)

- **Name the three methods of a collection `iter`, `iter_mut` and `into_iter`:** `iter(&self)` yields `&U`, `iter_mut(&mut self)` yields `&mut U`, `into_iter(self)` yields `U`.
- **Only for homogeneous collections, and only methods:** `str` has `chars` and `bytes`, and a free function such as `percent_encode` keeps its own name.
- **The returned type matches the method:** `iter` returns `Iter`, `iter_mut` returns `IterMut`, `into_iter` returns `IntoIter`, `keys` returns `Keys`. A function does the same where it fits (`percent_encode` returns `PercentEncode`).
- **Refer to the type through its module:** `vec::IntoIter`.

## Cargo features (C-FEATURE)

- **No placeholder words:** name a feature `abc`, not `use-abc` or `with-abc`. The standard-library feature is `std`.
- **Match the optional dependency:** Cargo's implicit feature for an optional dependency is its own name (`serde`), so an explicit feature uses the same name.
- **Features are additive:** a negative name such as `no-abc` is almost never right.

## Word order (C-WORD-ORDER)

- **One word order across the crate**, and the same as the standard library for similar things. The order itself doesn't matter, consistency does.
- **Errors are verb, object, then `Error`:** `ParseIntError`, `ParseBoolError`, `StripPrefixError`, so an address-parse error is `ParseAddrError`, not `AddrParseError`.

## Lint suppression

- **Use `#[expect(lint)]`, not `#[allow(lint)]`,** for a lint you mean to remove later, such as `dead_code` on a field that is not used yet. Once the lint stops firing, the compiler warns (`unfulfilled_lint_expectations`), which forces the cleanup.
- **Put it on the narrowest item:** the one field or function, never a module or crate.
- **Always give a reason:** `#[expect(dead_code, reason = "read by the exporter in the next commit")]`.
- **Use `allow` only when the lint fires on some builds and not others,** for example code used only on one platform, feature or in tests. An `expect` there fails on the builds where the lint does not fire.

```rust
// good
#[expect(dead_code, reason = "the sort column is read once sorting lands")]
sort: Option<Sort>,

// bad
#[allow(dead_code)]
sort: Option<Sort>,
```

## Testing

- **Put the actual value first in `assert_eq!`:** `assert_eq!(actual, expected)`. A failure then prints the value under test as `left` and the expectation as `right`, the same way every time, so the diff reads without checking the order.

```rust
// good
assert_eq!(area(3, 4), 12);

// bad
assert_eq!(12, area(3, 4));
```
