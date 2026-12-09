---
id: "@mintswarm/tenets:cpp/strong-interfaces"
statement: "Interfaces are explicit and strongly typed: no adjacent parameters of the same type that are easy to swap, no int or bool flags standing for options, no void* in public signatures, and few parameters."
strength: "should"
applies: { kind: ["design", "plan", "code"] }
check:
  gate: "clang-tidy"
  rules: ["bugprone-easily-swappable-parameters"]
---
## Rationale

A signature the compiler can check catches the mistakes reviews miss: swapped arguments, a `true` whose meaning is in another file.

## Implications

Covers [I.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-explicit), [I.4](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-typed), [I.23](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-nargs), [I.24](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-unrelated) and [F.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-logical). Distinct quantities get distinct types; options get an `enum class` or a small options struct.

## Compliant

- ```cpp
  void resize(Width w, Height h);
  void open(const std::filesystem::path& path, OpenMode mode);
  ```

## Contradicting

- ```cpp
  void resize(int width, int height) { /* … */ }
  ```
- `void open(const char* path, bool create, bool truncate, void* user_data)`: flags whose meaning is invisible at the call.
