---
id: "@mintswarm/tenets:cpp/typed-replacements"
statement: "Use the language's typed forms: nullptr, not NULL or 0; enum class, not plain enums; using, not typedef."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["hicpp-use-nullptr", "modernize-use-nullptr", "modernize-use-using"]
---
## Rationale

Each typed form removes a class of silent mistakes: `NULL` picks the integer overload, a plain enum converts to `int` and leaks its names into the surrounding scope, and `using` reads left to right, also for templates.

## Implications

Covers [ES.47](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-nullptr), [Enum.3](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#renum-class) and [T.43](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rt-using).

## Compliant

- ```cpp
  enum class Colour { red, green };
  using Handler = std::function<void(int)>;
  Widget* w = nullptr;
  ```

## Contradicting

- ```cpp
  typedef std::function<void(int)> Handler;
  Widget* w = NULL;
  ```
- `enum Colour { red, green };`: a plain enum (no clang-tidy 20 check catches it).
