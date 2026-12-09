---
id: "@mintswarm/tenets:cpp/no-unsafe-casts"
statement: "No C-style casts, reinterpret_cast or const_cast, and no static_cast down a class hierarchy; conversions are named casts that keep type safety."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-pro-type-const-cast", "cppcoreguidelines-pro-type-cstyle-cast", "cppcoreguidelines-pro-type-reinterpret-cast", "cppcoreguidelines-pro-type-static-cast-downcast", "google-readability-casting"]
---
## Rationale

A C-style cast does whichever conversion makes the code compile, including the ones that throw away constness or reinterpret bytes. Each of those is a place the type system stops protecting the program.

## Implications

Covers [ES.48](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-casts), [ES.49](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-casts-named), [ES.50](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-casts-const) and [C.146](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rh-dynamic_cast). Byte-level access uses `std::bit_cast` or `std::memcpy`; downcasts use `dynamic_cast` or a design that doesn't need them.

## Exceptions

`reinterpret_cast` where nothing else can express it (memory-mapped hardware addresses, an OS API that hands out pointers as integers), with a comment saying why; a `void*` context goes back to its type with `static_cast`.

## Compliant

- ```cpp
  const auto index = static_cast<std::size_t>(offset);
  const auto bits = std::bit_cast<std::uint32_t>(value);
  ```

## Contradicting

- ```cpp
  int index = (int)offset;
  auto* header = reinterpret_cast<Header*>(buffer);
  ```
