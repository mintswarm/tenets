---
id: "@mintswarm/tenets:cpp/headers"
statement: "Headers are self-contained and guarded, include what they use, define nothing that isn't inline, and never put using namespace or an unnamed namespace at header scope."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["misc-include-cleaner", "misc-definitions-in-headers", "google-global-names-in-headers", "google-build-namespaces"]
---
## Rationale

A header that relies on what its includers included breaks when they change; a definition or `using namespace` in a header leaks into every translation unit that includes it.

## Implications

Covers [SF.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-inline), [SF.7](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-using-directive), [SF.8](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-guards), [SF.9](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-cycles), [SF.10](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-implicit), [SF.11](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-contained) and [SF.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-unnamed). Include guards follow the repository's existing style (`#pragma once` or macros).

## Compliant

- ```cpp
  #pragma once
  #include <string>
  #include <string_view>
  namespace app { std::string greet(std::string_view name); }
  ```

## Contradicting

- ```cpp
  using namespace std;
  int counter = 0;
  namespace { void helper() {} }
  ```
