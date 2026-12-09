---
id: "@mintswarm/tenets:cpp/no-dangling"
statement: "Never return, store or capture a pointer, reference or view that outlives what it points to: no references to locals or temporaries, and no string_view or span of a temporary."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["bugprone-dangling-handle", "bugprone-return-const-ref-from-parameter", "clang-diagnostic-return-stack-address", "clang-diagnostic-dangling"]
---
## Rationale

A dangling reference compiles, often works in tests, and corrupts memory in production. Views (`std::string_view`, `std::span`) make it easy to keep a reference without noticing.

## Implications

Covers [F.42](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-return-ptr), [F.43](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-dangle), [ES.65](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-deref) and [R.37](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-smartptrget). Views are parameters and short-lived locals; an object that needs the data owns a copy.

## Compliant

- ```cpp
  std::string greeting(std::string_view name) { return "hello, " + std::string(name); }
  ```

## Contradicting

- ```cpp
  const std::string& greeting(const std::string& name) { std::string s = "hello, " + name; return s; }
  std::string_view label = make_label();   // the temporary string dies at the semicolon
  ```
