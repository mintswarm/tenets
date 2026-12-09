---
id: "@mintswarm/tenets:cpp/coroutines"
statement: "Coroutines take parameters by value, are not lambdas with captures, and never suspend while holding a lock."
strength: "should"
applies: { kind: ["code", "test"] }
when: { standard: { min: 20 } }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-avoid-capturing-lambda-coroutines", "cppcoreguidelines-avoid-reference-coroutine-parameters", "cppcoreguidelines-no-suspend-with-lock"]
---
## Rationale

A coroutine outlives its first suspension point, but its reference parameters and the lambda object holding its captures may not. A lock held across `co_await` blocks other threads for an unbounded time, or is released on a different thread.

## Implications

Covers [CP.51](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rcoro-capture), [CP.52](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rcoro-locks) and [CP.53](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rcoro-reference-parameters). clang-tidy sees a lock held across a suspension only when the lock's type is spelt out (`std::lock_guard<std::mutex>`, not `std::lock_guard`), so reviews watch for the deduced form.

## Compliant

- ```cpp
  task<void> upload(std::string path, std::vector<std::byte> data) { co_await store(path, data); }
  ```

## Contradicting

- ```cpp
  task<void> upload(const std::string& path) { co_await store(path); }
  task<void> flush() { std::lock_guard<std::mutex> lock{mutex_}; co_await sink_.write(buffer_); }
  ```
