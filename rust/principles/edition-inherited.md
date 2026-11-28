---
id: "@mintswarm/tenets:rust/edition-inherited"
statement: "The edition is set once, in [workspace.package] of the root Cargo.toml, and every crate inherits it."
strength: "should"
applies: { kind: ["code"], paths: ["**/Cargo.toml"] }
check: { gate: "workspace", rules: ["edition-inherited"] }
---
## Rationale

One declaration can't drift: crates on different editions parse and lint differently.

## Implications

A new crate starts with `edition.workspace = true`. Changing the edition is one edit, and its fallout is fixed in the same PR.

## Compliant

- ```toml path=crates/core/Cargo.toml
  [package]
  name = "core"
  edition.workspace = true
  ```

## Contradicting

- A crate that sets its own edition.
  ```toml path=crates/core/Cargo.toml
  [package]
  name = "core"
  edition = "2021"
  ```
