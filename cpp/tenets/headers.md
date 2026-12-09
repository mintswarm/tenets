---
id: "@mintswarm/tenets:cpp/headers"
statement: "Every file includes what it uses and nothing it doesn't; headers are self-contained and guarded, have no include cycles, define nothing that isn't inline, and put no using-directive, global using-declaration or unnamed namespace at header scope."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cert-dcl59-cpp", "fuchsia-header-anon-namespaces", "google-build-namespaces", "google-global-names-in-headers", "misc-definitions-in-headers", "misc-include-cleaner"]
---
## Rationale

A header that relies on what its includers included breaks when they change; a definition or `using namespace` in a header leaks into every translation unit that includes it.

## Implications

Covers [SF.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-inline), [SF.7](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-using-directive), [SF.8](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-guards), [SF.9](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-cycles), [SF.10](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-implicit), [SF.11](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-contained) and [SF.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rs-unnamed). Include guards follow the repository's existing style (`#pragma once` or macros).

## Compliant

- ```cpp path=include/app/greet.hpp
  #pragma once
  #include <string>
  #include <string_view>
  namespace app { std::string greet(std::string_view name); }
  ```

## Contradicting

- ```cpp path=include/app/counter.hpp
  using namespace std;
  int counter = 0;
  namespace { void helper() {} }
  ```
