---
id: "@mintswarm/tenets:rust/dependencies-in-workspace"
statement: "Dependency versions are declared once, in [workspace.dependencies] of the root Cargo.toml, and crates take them with workspace = true."
strength: "should"
applies: { kind: ["plan", "code"], paths: ["**/Cargo.toml"] }
check: { gate: "workspace", rules: ["dependencies-in-workspace"] }
---
## Rationale

One version per dependency across the workspace: no duplicate builds and no crates disagreeing about a type.

## Compliant

- ```toml path=crates/core/Cargo.toml
  [dependencies]
  serde = { workspace = true, features = ["derive"] }
  ```

## Contradicting

- ```toml path=crates/core/Cargo.toml
  [dependencies]
  serde = "1.0"
  ```
