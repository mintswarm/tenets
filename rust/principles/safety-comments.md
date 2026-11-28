---
id: "@mintswarm/tenets:rust/safety-comments"
statement: "Every unsafe block has a // SAFETY: comment saying why it is sound."
strength: "must"
applies: { kind: ["code"], paths: ["**/*.rs"] }
check: { gate: "clippy", rules: ["clippy::undocumented_unsafe_blocks"] }
---
## Rationale

Soundness can't be checked by the compiler here, so the argument has to be written where a reviewer sees it.

## Compliant

- ```rust
  // SAFETY: `idx < self.len` was checked above, so the read is in bounds.
  unsafe { *self.ptr.add(idx) }
  ```

## Contradicting

- An `unsafe` block with no comment, or a comment that only says what the block does.
