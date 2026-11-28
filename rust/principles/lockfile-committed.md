---
id: "@mintswarm/tenets:rust/lockfile-committed"
statement: "Cargo.lock at the workspace root is committed."
strength: "should"
applies: { kind: ["code"], paths: ["Cargo.lock", ".gitignore"] }
check: { gate: "workspace", rules: ["lockfile-committed"] }
---
## Rationale

Builds and gates resolve the same dependency versions everywhere, and a dependency update is a visible diff.

## Compliant

- `Cargo.lock` is tracked, and `cargo build --locked` succeeds.

## Contradicting

- `Cargo.lock` listed in `.gitignore`.
