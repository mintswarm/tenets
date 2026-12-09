---
id: "@mintswarm/tenets:cpp/noexcept-cleanup"
statement: "Destructors, deallocation, swap and move operations don't throw, and move operations and swap are declared noexcept."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["bugprone-exception-escape", "cppcoreguidelines-noexcept-destructor", "cppcoreguidelines-noexcept-move-operations", "cppcoreguidelines-noexcept-swap"]
---
## Rationale

Cleanup that can fail leaves no safe way out of an error. Standard containers also fall back to copying when moves aren't `noexcept`, so a missing `noexcept` turns a cheap reallocation into an expensive one.

## Implications

Covers [C.36](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-dtor-fail), [C.37](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-dtor-noexcept), [C.66](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-move-noexcept), [C.84](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-swap-fail), [C.85](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-swap-noexcept) and [E.16](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-never-fail).

## Compliant

- ```cpp
  class Buffer {
  public:
      ~Buffer();
      Buffer(const Buffer& other);
      Buffer& operator=(const Buffer& other);
      Buffer(Buffer&& other) noexcept;
      Buffer& operator=(Buffer&& other) noexcept;
      friend void swap(Buffer& a, Buffer& b) noexcept;
  };
  ```

## Contradicting

- ```cpp
  Buffer(Buffer&& other);
  ~Connection() { if (!flush()) throw FlushError{}; }
  ```
