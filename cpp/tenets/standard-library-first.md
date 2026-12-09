---
id: "@mintswarm/tenets:cpp/standard-library-first"
statement: "Use the standard library before writing an equivalent: std::vector as the default container, algorithms and ranges over hand-written loops, std::string_view for read-only strings, std::optional for maybe-values."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
---
## Rationale

Standard components are correct, optimised and known to every reader; a hand-written replacement is code to review, test and maintain.

## Implications

Covers [SL.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rsl-lib), [SL.con.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rsl-vector), [SL.str.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rstr-view), [P.13](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rp-lib), [ES.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-lib) and [ES.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-abstr).

## Exceptions

A measured performance need the standard component can't meet, recorded with the measurement.

## Compliant

- ```cpp
  const auto it = std::ranges::find_if(users, [&](const User& u) { return u.id == id; });
  std::optional<User> find_user(UserId id);
  ```

## Contradicting

- A hand-written linked list where `std::vector` would do.
- ```cpp
  User* find_user(UserId id);   // nullptr means "not found", ownership unclear
  ```
