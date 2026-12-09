---
id: "@mintswarm/tenets:cpp/macros-last-resort"
statement: "Macros only for what the language can't express (include guards, conditional compilation, stringising); constants are constexpr, functions are functions, and enumerations are enums."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-macro-to-enum", "cppcoreguidelines-macro-usage"]
---
## Rationale

Macros ignore scope, types and namespaces, and a function-like macro evaluates its arguments as many times as it mentions them.

## Implications

Covers [ES.30](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-macros), [ES.31](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-macros2), [ES.33](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-macros3) and [Enum.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#renum-macro). A macro that remains has a unique, prefixed name that can't clash with another library's.

## Compliant

- ```cpp
  constexpr std::size_t max_retries = 5;
  constexpr int square(int x) { return x * x; }
  ```

## Contradicting

- ```cpp
  #define MAX_RETRIES 5
  #define SQUARE(x) ((x) * (x))
  ```
