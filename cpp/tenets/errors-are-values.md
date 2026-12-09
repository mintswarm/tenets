---
id: "@mintswarm/tenets:cpp/errors-are-values"
statement: "A function that can fail returns its error in a way the caller can't ignore: std::expected (or the codebase's equivalent) or a [[nodiscard]] error type; nothing throws."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
when: { exceptions: false }
check:
  gate: "clang-tidy"
  rules: ["bugprone-unused-return-value"]
---
## Rationale

Where exceptions are disabled, the return value is the only channel for failure, and an error that can be dropped silently is dropped.

## Implications

Covers [E.27](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-no-throw-codes), [E.28](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-no-throw) and [I.10](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-except). Applies where the build disables exceptions (the pack's `exceptions` parameter is `false`). Each layer uses one error type and converts at its boundary; a failure that can't be handled is reported and terminates deliberately. `std::expected` is C++23; before it, the codebase's equivalent. The unused-result check also covers results such as `std::remove`'s, which are not errors but are as wrong to drop.

## Compliant

- ```cpp
  [[nodiscard]] std::expected<Config, ParseError> parse_config(std::string_view text);
  ```

## Contradicting

- ```cpp
  std::expected<Config, ParseError> parse_config(std::string_view text);   // no [[nodiscard]]
  parse_config(text);                                                      // the error is dropped
  ```
- `bool parse_config(std::string_view text, Config& out)` whose result call sites ignore.
- `errno = EINVAL;`: failure reported through global state.
