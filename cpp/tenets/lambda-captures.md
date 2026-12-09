---
id: "@mintswarm/tenets:cpp/lambda-captures"
statement: "A lambda that outlives its scope captures by value, never by reference; and [=] is not used where it silently captures this."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-misleading-capture-default-by-value"]
---
## Rationale

A reference captured by a callback, a task or a stored function dangles when the scope ends. `[=]` reads as "copies everything" while it captures `this` by pointer.

## Implications

Covers [F.52](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-reference-capture), [F.53](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-value-capture) and [F.54](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-this-capture). Lambdas used on the spot (algorithms, immediate calls) may capture by reference.

## Compliant

- ```cpp
  pool.submit([job = std::move(job)]() mutable { job.run(); });
  std::ranges::for_each(items, [&](const Item& i) { total += i.size; });
  ```

## Contradicting

- ```cpp
  timer.on_fire([=] { refresh(); });         // captures this, not a copy
  ```
- `pool.submit([&] { job.run(); })`: a reference capture in a task that runs after the function returns.
