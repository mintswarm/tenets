---
id: "@mintswarm/tenets:cpp/initialise-everything"
statement: "Every object is initialised where it is declared; members with a constant initial value get it from a default member initialiser, others from the constructor's initialiser list in declaration order, never by assignment in the constructor body."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-init-variables", "cppcoreguidelines-prefer-member-initializer", "cppcoreguidelines-pro-type-member-init", "cppcoreguidelines-use-default-member-init"]
---
## Rationale

Reading an uninitialised object is undefined behaviour, and the bug moves with the optimiser. Initialising at declaration also keeps the value next to the name, and initialiser lists run in declaration order whatever order they are written in.

## Implications

Covers [ES.20](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-always), [ES.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-introduce), [ES.22](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-init), [C.41](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-complete), [C.47](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-order), [C.48](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-in-class-initializer) and [C.49](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-initialize). A variable is declared only once its value is known.

## Compliant

- ```cpp
  struct Retry {
      int attempts = 3;
      std::chrono::milliseconds delay{100};
  };
  const int count = parse_count(input);
  ```

## Contradicting

- ```cpp
  int count;
  if (ready) count = parse_count(input);
  ```
- ```cpp
  Retry::Retry() { attempts = 3; }
  ```
