---
id: "@mintswarm/tenets:rust/public-items-documented"
statement: "Every crate has a crate-level //! comment and every public item a doc comment."
strength: "should"
applies: { kind: ["code"], paths: ["**/*.rs"] }
check: { gate: "clippy", rules: ["missing_docs"] }
---
## Rationale

The docs are the contract callers read; an undocumented public item is a contract nobody wrote.

## Implications

The workspace lints set `missing_docs = "deny"`.

## Compliant

- ```rust
  //! Reads and writes the runner's SQLite store.

  /// Opens the store at `path`, creating it if it doesn't exist.
  pub fn open(path: &Path) -> Result<Store, StoreError> { … }
  ```

## Contradicting

- A `pub fn` with no `///` comment.
- A `lib.rs` with no `//!` comment.
