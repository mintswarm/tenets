---
id: "@mintswarm/tenets:rust/integration-tests-in-tests-dir"
statement: "Integration tests live in the crate's tests/ directory and use only its public API."
strength: "should"
applies: { kind: ["plan", "test"], paths: ["**/tests/**/*.rs"] }
---
## Rationale

They exercise the crate the way a caller would, so they catch what the public API gets wrong.

## Compliant

- `crates/store/tests/reopen.rs` opening a store through `store::open`.

## Contradicting

- An end-to-end test inside `src/` reaching into private modules.
