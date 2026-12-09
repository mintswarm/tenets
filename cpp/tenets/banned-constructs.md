---
id: "@mintswarm/tenets:cpp/banned-constructs"
statement: "No goto, no C-style variadic functions and no access to unions without a tag; use structured control flow, variadic templates and std::variant."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-avoid-goto", "cppcoreguidelines-pro-type-vararg", "cppcoreguidelines-pro-type-union-access"]
---
## Rationale

Each of these bypasses what the type system and scoping give for free: `goto` skips destructors' guarantees of structure, varargs have no types, and a bare union lets the program read a member it never wrote.

## Implications

Covers [ES.76](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-goto), [F.55](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#f-varargs), [ES.34](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-ellipses), [C.181](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ru-naked) and [C.183](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ru-pun).

## Exceptions

Calling an existing C variadic API from inside a typed wrapper, with the suppression the repository's lint rules ask for.

## Compliant

- ```cpp
  const std::variant<int, std::string> value = 42;
  template <typename... Args> void log(std::format_string<Args...> fmt, Args&&... args);
  ```

## Contradicting

- ```cpp
  union Value { int i; float f; };
  float as_float(Value v) { return v.f; }
  std::printf("%d items", count);
  ```
