---
id: "@mintswarm/tenets:rust/narrow-lint-suppression"
statement: "A lint is suppressed only with #[expect(lint, reason = \"…\")] on the smallest item that needs it."
strength: "should"
applies: { kind: ["code", "test"], paths: ["**/*.rs"] }
check: { gate: "clippy", rules: ["clippy::allow_attributes", "clippy::allow_attributes_without_reason"] }
---
## Rationale

`expect` fails once the suppression is no longer needed, so stale suppressions don't pile up; the reason says why the lint is wrong here.

## Compliant

- ```rust
  #[expect(clippy::cast_possible_truncation, reason = "the length is checked against u16::MAX above")]
  let len = buf.len() as u16;
  ```

## Contradicting

- A crate-wide `#![allow(clippy::unwrap_used)]`.
- `#[allow(dead_code)]` on a function.
- `#[expect(clippy::too_many_lines)]` without a reason.
