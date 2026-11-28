---
id: "@mintswarm/tenets:rust/target-dir-under-build"
statement: "Cargo writes build output to {{ target_dir }}, set by target-dir in [build] of .cargo/config.toml."
strength: "must"
applies: { kind: ["code"], paths: [".cargo/config.toml"] }
refines: "@mintswarm/tenets:repository/build-artefacts-under-build"
check: { gate: "workspace", rules: ["target-dir-under-build"] }
---
## Rationale

Cargo's default `target/` sits next to the sources; one build root is cleaned and ignored in one place.

## Compliant

- ```toml path=.cargo/config.toml
  [build]
  target-dir = "build/target"
  ```

## Contradicting

- No `.cargo/config.toml`, so output goes to `target/`.
- A `[build]` section without `target-dir`.
