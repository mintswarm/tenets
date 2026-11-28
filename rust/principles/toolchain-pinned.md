---
id: "@mintswarm/tenets:rust/toolchain-pinned"
statement: "The toolchain is pinned in rust-toolchain.toml, at Rust 1.85 or later, with the rustfmt and clippy components."
strength: "must"
applies: { kind: ["code"], paths: ["rust-toolchain.toml"] }
check: { gate: "workspace", rules: ["toolchain-pinned"] }
---
## Rationale

Every machine and every agent builds with the same compiler, formatter and linter, so a gate never passes in one place and fails in another. 1.85 is the first release with edition 2024 and rustfmt's `style_edition`.

## Implications

Moving the toolchain is a change of its own, with the lint and format fallout fixed in the same PR.

## Compliant

- A pinned release with both components.
  ```toml path=rust-toolchain.toml
  [toolchain]
  channel = "1.89"
  components = ["rustfmt", "clippy"]
  ```

## Contradicting

- No `rust-toolchain.toml`: the build uses whatever toolchain the machine has.
- A pin without clippy.
  ```toml path=rust-toolchain.toml
  [toolchain]
  channel = "1.89"
  components = ["rustfmt"]
  ```
