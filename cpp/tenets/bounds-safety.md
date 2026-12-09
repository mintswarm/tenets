---
id: "@mintswarm/tenets:cpp/bounds-safety"
statement: "No pointer arithmetic, no arrays decaying to pointers and no C arrays; ranges are passed as std::span or a container, and walked with range-for or algorithms."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-pro-bounds-pointer-arithmetic", "cppcoreguidelines-pro-bounds-array-to-pointer-decay", "cppcoreguidelines-avoid-c-arrays", "modernize-avoid-c-arrays"]
---
## Rationale

Out-of-bounds access is the largest single source of memory-safety bugs, and a pointer that has lost its array's length can't be checked.

## Implications

Covers [ES.27](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-stack), [ES.42](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-ptr), [I.13](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-array), [F.24](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-range), [SL.con.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rsl-arrays) and [SL.con.3](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rsl-bounds). Before C++20, a pointer and a length travel together in a small view type rather than as two parameters.

## Compliant

- ```cpp
  int checksum(std::span<const std::byte> data);
  std::array<int, 4> counts{};
  for (const auto& entry : entries) total += entry.size;
  ```

## Contradicting

- ```cpp
  int counts[4];
  for (auto* p = first; p != first + n; ++p) total += *p;
  ```
- `int checksum(const std::byte* data, std::size_t size)`: a pointer and a length as two parameters.
