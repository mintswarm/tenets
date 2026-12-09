---
id: "@mintswarm/tenets:cpp/concurrency"
statement: "No data races: sharing is kept to a minimum, shared mutable data is guarded by a mutex held through a named RAII lock (scoped_lock for several) with no unknown code called under it, condition variables wait with a predicate, and volatile is never used for synchronisation."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["bugprone-unused-raii"]
---
## Rationale

A data race is undefined behaviour, and races show up under load rather than in tests. Locks taken and released by hand leak on early returns and exceptions; a wait without a predicate wakes spuriously.

## Implications

Covers [CP.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-races), [CP.3](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-data), [CP.8](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-volatile), [CP.20](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-raii), [CP.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-lock), [CP.22](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-unknown), [CP.42](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-wait) and [CP.44](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rconc-name). Designs say which thread owns which data before code is written. The unused-guard check flags any unnamed scope guard, not only locks: every RAII guard is named.

## Compliant

- ```cpp
  const std::scoped_lock lock{from.mutex, to.mutex};
  ```
- ```cpp
  std::unique_lock lock{mutex_};
  ready_.wait(lock, [&] { return !queue_.empty(); });
  ```

## Contradicting

- ```cpp
  std::lock_guard<std::mutex>{mutex_};        // destroyed at once: locks only for this statement
  update();                                   // runs unlocked
  ```
- `mutex_.lock(); update(); mutex_.unlock();`: a lock released by hand.
- `volatile bool done` used as a flag between threads.
