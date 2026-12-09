---
id: "@mintswarm/tenets:cpp/const-by-default"
statement: "Objects that don't change after initialisation are const, member functions that don't modify are const, and values known at compile time are constexpr."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["misc-const-correctness", "readability-make-member-function-const"]
---
## Rationale

`const` tells the reader which values stay fixed and lets the compiler hold the code to it; `constexpr` moves work to compile time and proves the value has no runtime dependency.

## Implications

Covers [Con.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconst-immutable), [Con.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconst-fct), [Con.3](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconst-ref), [Con.4](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconst-const) and [Con.5](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconst-constexpr).

## Compliant

- ```cpp
  const auto config = load_config(path);
  std::size_t size() const noexcept { return size_; }
  constexpr std::size_t page_size = 4096;
  ```

## Contradicting

- ```cpp
  Config config = load_config(path);   // never modified
  std::size_t size() { return size_; }
  ```
