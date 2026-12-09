---
id: "@mintswarm/tenets:cpp/constrained-templates"
statement: "Every template parameter is constrained with a concept or a requires-clause, preferring the standard concepts."
strength: "should"
applies: { kind: ["design", "plan", "code"] }
when: { standard: { min: 20 } }
---
## Rationale

An unconstrained template accepts anything and fails deep inside its body with an error about the implementation; a constraint states the requirement and fails at the call.

## Implications

Covers [T.10](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rt-concepts), [T.11](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rt-std-concepts), [T.13](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rt-shorthand) and [T.47](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rt-visible). Applies from C++20 (the pack's `standard` parameter).

## Compliant

- ```cpp
  template <std::integral T> T gcd(T a, T b);
  void sort_all(std::ranges::random_access_range auto& r);
  ```

## Contradicting

- ```cpp
  template <typename T> T gcd(T a, T b);
  ```
