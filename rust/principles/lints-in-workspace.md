---
id: "@mintswarm/tenets:rust/lints-in-workspace"
statement: "Lint levels are set once, in [workspace.lints] of the root Cargo.toml, and every crate takes them with [lints] workspace = true."
strength: "should"
applies: { kind: ["code"], paths: ["**/Cargo.toml"] }
check: { gate: "workspace", rules: ["lints-in-workspace"] }
---
## Rationale

Every crate is held to the same rules, and the checks other principles rely on (`unwrap_used`, `missing_docs`, `undocumented_unsafe_blocks`) are on everywhere.

## Compliant

- ```toml path=crates/core/Cargo.toml
  [lints]
  workspace = true
  ```

## Contradicting

- A crate without a `[lints]` table: it gets no workspace lints at all.
- A crate that sets its own levels in `[lints.clippy]`.
