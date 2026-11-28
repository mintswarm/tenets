---
id: "@mintswarm/tenets:rust/expect-states-invariant"
statement: "Outside tests, expect is used only with a message that states the invariant that makes it safe."
strength: "should"
applies: { kind: ["code"], paths: ["**/*.rs"] }
---
## Rationale

The message is the proof sketch: a reader sees why the panic can't happen, and if it does, the panic says which assumption broke.

## Compliant

- ```rust
  let first = parts.next().expect("split always yields at least one part");
  ```

## Contradicting

- ```rust
  let cfg = load().expect("failed");
  ```
- `expect` on input from outside the process (a file, the network, user input): that is an error to return, not an invariant.
