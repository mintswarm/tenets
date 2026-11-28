---
id: "@mintswarm/tenets:rust/clippy-clean"
statement: "Clippy is clean with warnings denied, across the workspace and all targets."
strength: "should"
applies: { kind: ["code", "test"] }
check: { gate: "clippy" }
---
## Rationale

A warning nobody fixes becomes noise that hides the next one.

## Compliant

- `cargo clippy --workspace --all-targets -- -D warnings` exits 0.

## Contradicting

- Any clippy warning, in any target, tests included.
