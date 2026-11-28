---
id: "@mintswarm/tenets:rust/features-additive"
statement: "Cargo features are additive: enabling a feature never removes or changes behaviour."
strength: "must"
applies: { kind: ["design", "plan", "code"], paths: ["**/Cargo.toml", "**/*.rs"] }
---
## Rationale

Cargo unifies features across the dependency graph, so any crate can switch a feature on for everyone; a feature that changes behaviour breaks crates that never asked for it.

## Compliant

- A `postgres` feature that adds a store backend next to the default one.

## Contradicting

- A `no-tls` feature that turns TLS off.
- `#[cfg(feature = "fast")]` choosing a different algorithm with different results.
