---
id: "@mintswarm/tenets:cpp/no-mutable-globals"
statement: "No mutable global or namespace-scope state, and no global initialiser that depends on another translation unit's globals."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-avoid-non-const-global-variables", "cppcoreguidelines-interfaces-global-init"]
---
## Rationale

Global mutable state is a hidden parameter of every function that touches it, a data race waiting for a second thread, and initialisation order across translation units is unspecified.

## Implications

Covers [I.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-global), [I.3](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-singleton), [I.22](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-global-init) and [R.6](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-global). State is passed in or owned by an object; a constant that needs computing is a `constexpr` or a function-local static.

## Compliant

- ```cpp
  constexpr std::string_view default_host = "localhost";
  const Registry& registry() { static const Registry r = load_registry(); return r; }
  ```

## Contradicting

- ```cpp
  int request_count = 0;
  Registry global_registry = load_registry();
  ```
