---
id: "@mintswarm/tenets:rust/unsafe-code-level"
statement: "unsafe_code is set to {{ unsafe_code }} for the whole workspace."
strength: "must"
applies: { kind: ["design", "plan", "code"], paths: ["Cargo.toml"] }
check: { gate: "workspace", rules: ["unsafe-code-level"] }
---
## Rationale

Unsafe code is where memory safety rests on people rather than the compiler; the workspace decides once how much of it there may be.

## Implications

With `forbid`, a design that needs `unsafe` changes the setting first, as its own decision. With `deny`, each use carries `#[expect(unsafe_code, reason = "…")]`.

## Compliant

- ```toml path=Cargo.toml
  [workspace.lints.rust]
  unsafe_code = "forbid"
  ```

## Contradicting

- No `unsafe_code` level in `[workspace.lints.rust]`.
