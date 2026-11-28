---
id: "@mintswarm/tenets:rust/typed-errors-in-libraries"
statement: "Library code returns typed errors: an error enum per module or crate that implements std::error::Error."
strength: "should"
applies: { kind: ["design", "plan", "code"], paths: ["**/*.rs"] }
---
## Rationale

Callers can match on what went wrong and decide what to do; a catch-all error makes every failure look the same.

## Implications

Each new failure mode is a new variant, and callers see it at compile time.

## Exceptions

- A binary's top level (`main` and the code that only reports errors) may use a catch-all type such as `anyhow::Error`.

## Compliant

- ```rust
  #[derive(Debug, thiserror::Error)]
  pub enum StoreError {
      #[error("the store is locked by another runner")]
      Locked,
      #[error(transparent)]
      Io(#[from] std::io::Error),
  }
  pub fn open(path: &Path) -> Result<Store, StoreError> { … }
  ```

## Contradicting

- A library function returning `anyhow::Result<T>` or `Result<T, Box<dyn Error>>`.
- An error type that is a `String`.
