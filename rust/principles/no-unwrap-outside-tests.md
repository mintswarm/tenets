---
id: "@mintswarm/tenets:rust/no-unwrap-outside-tests"
statement: "unwrap is used only in tests."
strength: "should"
applies: { kind: ["code"], paths: ["**/*.rs"] }
refines: "@mintswarm/tenets:rust/typed-errors-in-libraries"
check: { gate: "clippy", rules: ["clippy::unwrap_used"] }
---
## Rationale

An `unwrap` is a panic with no explanation. Outside tests, a failure is either an error to return or an invariant to state (see `expect-states-invariant`).

## Implications

The workspace lints set `unwrap_used = "deny"`, and `clippy.toml` sets `allow-unwrap-in-tests = true`.

## Exceptions

- `#[test]` functions and `#[cfg(test)]` code.
- An integration-test crate in `tests/` that starts with `#![cfg(test)]`.

## Compliant

- ```rust
  #[test]
  fn parses() {
      let v: Version = "1.2.3".parse().unwrap();
      assert_eq!(v.major, 1);
  }
  ```

## Contradicting

- ```rust
  pub fn load(path: &Path) -> Config {
      toml::from_str(&std::fs::read_to_string(path).unwrap()).unwrap()
  }
  ```
