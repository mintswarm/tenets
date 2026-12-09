---
id: "@mintswarm/tenets:cpp/narrow-lint-suppression"
statement: "A clang-tidy check is suppressed only with NOLINT or NOLINTNEXTLINE naming the check and saying why, on the line that needs it."
strength: "should"
applies: { kind: ["code", "test"] }
---
## Rationale

A named, local suppression says which check is wrong here and why; a blanket one hides every future warning on that code.

## Compliant

- ```cpp
  // The UART's registers are memory-mapped at a fixed address.
  auto* uart = reinterpret_cast<volatile UartRegisters*>(0x4000'0000);  // NOLINT(cppcoreguidelines-pro-type-reinterpret-cast)
  ```

## Contradicting

- A bare `// NOLINT` with no check named.
- `NOLINTBEGIN` and `NOLINTEND` around a whole file.
- A check named without a reason.
