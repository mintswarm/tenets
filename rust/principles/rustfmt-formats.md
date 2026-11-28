---
id: "@mintswarm/tenets:rust/rustfmt-formats"
statement: "rustfmt formats all Rust code, configured by rustfmt.toml with max_width = {{ max_width }}; nothing is formatted by hand or exempted from it."
strength: "must"
applies: { kind: ["code", "test"] }
check: { gate: "rustfmt" }
---
## Rationale

Formatting is never a review topic, and diffs show only real changes.

## Implications

Agents run `cargo fmt --all` before committing.

## Compliant

- `cargo fmt --all --check` exits 0.

## Contradicting

- `#![rustfmt::skip]` at the top of a module.
- A file `cargo fmt --all --check` would rewrite.
