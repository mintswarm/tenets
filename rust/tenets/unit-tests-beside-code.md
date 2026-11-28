---
id: "@mintswarm/tenets:rust/unit-tests-beside-code"
statement: "Unit tests live in a #[cfg(test)] mod tests next to the code they test."
strength: "should"
applies: { kind: ["plan", "test"], paths: ["**/*.rs"] }
---
## Rationale

Tests next to the code can reach private items and move with it.

## Compliant

- ```rust
  #[cfg(test)]
  mod tests {
      use super::*;
      #[test]
      fn rejects_empty() { assert!(parse("").is_err()); }
  }
  ```

## Contradicting

- A unit test of a private function placed in `tests/` by making the function `pub`.
