---
id: "@mintswarm/tenets:rust/unsafe-code-level"
statement: "The unsafe_code lint level is set once, in [workspace.lints.rust], and code stays within it."
strength: "should"
applies: { kind: ["design", "plan", "code"], paths: ["Cargo.toml"] }
check: { gate: "workspace", rules: ["unsafe-code-level"] }
---
## Rationale

Unsafe code is where memory safety rests on people rather than the compiler; the workspace decides once how much of it there may be.

## Implications

The level is the repository's choice (the `unsafe_code` parameter, read from `Cargo.toml`). Under `forbid`, a design that needs `unsafe` changes the level first, as its own decision. Under `deny`, each use carries `#[expect(unsafe_code, reason = "…")]`.

## Compliant

- ```toml path=Cargo.toml
  [workspace.lints.rust]
  unsafe_code = "forbid"
  ```

## Contradicting

- No `unsafe_code` level in `[workspace.lints.rust]`.
