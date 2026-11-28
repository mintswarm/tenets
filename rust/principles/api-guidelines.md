---
id: "@mintswarm/tenets:rust/api-guidelines"
statement: "Names and public APIs follow the Rust API Guidelines."
strength: "should"
applies: { kind: ["design", "plan", "code"], paths: ["**/*.rs"] }
---
## Rationale

Users of a crate can guess names and behaviour from what every other crate does.

## Implications

Reviewers judge public surface against <https://rust-lang.github.io/api-guidelines/checklist.html>.

## Compliant

- Conversions named `as_`, `to_` and `into_` by cost and ownership (C-CONV).
- Public types implement the common traits that apply: `Debug`, `Clone`, `PartialEq`… (C-COMMON-TRAITS).

## Contradicting

- A getter named `get_name` (C-GETTER).
- A public error type that doesn't implement `std::error::Error` (C-GOOD-ERR).
