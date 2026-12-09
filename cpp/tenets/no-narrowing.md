---
id: "@mintswarm/tenets:cpp/no-narrowing"
statement: "No implicit narrowing conversions; a conversion that can lose value is explicit and checked."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-narrowing-conversions", "bugprone-narrowing-conversions"]
---
## Rationale

Silent truncation of an integer or a floating-point value produces wrong results with no error, often far from the conversion.

## Implications

Covers [ES.46](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-narrowing). Where a narrowing is intended, the code checks the range first and converts with a named cast.

## Compliant

- ```cpp
  if (size > std::numeric_limits<std::uint16_t>::max()) return Error::too_large;
  const auto length = static_cast<std::uint16_t>(size);
  ```

## Contradicting

- ```cpp
  int count = items.size();
  int whole = ratio * 100.0;
  ```
