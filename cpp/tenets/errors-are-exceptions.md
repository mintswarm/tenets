---
id: "@mintswarm/tenets:cpp/errors-are-exceptions"
statement: "A function that can't do its job throws, by value, a type derived from std::exception, and handlers catch by reference; error codes are not used to report failure."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
when: { exceptions: true }
check:
  gate: "clang-tidy"
  rules: ["cert-err09-cpp", "cert-err61-cpp", "hicpp-exception-baseclass", "misc-throw-by-value-catch-by-reference"]
---
## Rationale

An exception can't be ignored by accident and carries its failure past every caller that can't handle it, without each one having to forward a code. Throwing a type that isn't an exception, or catching by value, loses what went wrong.

## Implications

Covers [E.1](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-design), [E.2](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-throw), [E.3](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-errors), [E.14](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-exception-types), [E.15](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-exception-ref), [E.17](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-not-always), [E.18](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#re-catch) and [I.10](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#ri-except). Applies where the build enables exceptions (the pack's `exceptions` parameter). Handlers are few: a function catches only what it can handle, and cleanup is done by destructors, not by try and catch. Expected outcomes, such as a lookup that finds nothing, are values (`std::optional`), not exceptions.

## Compliant

- ```cpp
  Config parse_config(std::string_view text);   // throws ParseError, derived from std::runtime_error
  try { run(); } catch (const std::exception& e) { report(e); }
  ```

## Contradicting

- ```cpp
  throw "connection lost";
  catch (std::exception e) { }
  ```
- `int parse_config(std::string_view text, Config& out)` returning an error code.
