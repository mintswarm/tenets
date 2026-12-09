---
id: "@mintswarm/tenets:cpp/raii-ownership"
statement: "Every resource is owned by an object whose destructor releases it; no naked new or delete, and no malloc, free or manual release calls."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-no-malloc", "cppcoreguidelines-owning-memory"]
---
## Rationale

A release that has to be written by hand is a release that an early return, an exception or a later edit skips. Tying release to scope makes leaks and double releases structurally impossible.

## Implications

Memory goes in containers or smart pointers; files, sockets, locks and C handles get a small owning wrapper (or `std::unique_ptr` with a deleter). Raw pointers and references never own. Covers [R.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-raii), [R.3](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-ptr), [R.10](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-mallocfree), [R.11](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-newdelete), [R.12](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-immediate-alloc), [R.13](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-single-alloc) and [I.11](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-raw).

## Exceptions

The implementation of an owning type itself, and calls into C APIs that hand back a pointer they keep owning.

## Compliant

- ```cpp
  auto widget = std::make_unique<Widget>(config);
  std::vector<std::byte> buffer(size);
  socket.read(buffer);
  ```
- ```cpp
  std::ifstream file{path};
  file >> header;
  const std::scoped_lock lock{mutex_};
  ```

## Contradicting

- ```cpp
  Widget* widget = new Widget(config);
  use(*widget);
  delete widget;
  ```
- ```cpp
  auto* buffer = static_cast<char*>(std::malloc(size));
  ```
