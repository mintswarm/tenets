---
id: "@mintswarm/tenets:cpp/parameter-passing"
statement: "Inputs are taken by value when cheap to copy and by const reference otherwise; outputs are returned, several at once as a struct; a forwarding reference is std::forward-ed and an rvalue reference parameter is moved from."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-missing-std-forward", "cppcoreguidelines-rvalue-reference-param-not-moved", "performance-unnecessary-value-param"]
---
## Rationale

The parameter's type tells the reader what the function does with the argument. Output parameters hide data flow and force callers to declare objects before they have values for them.

## Implications

Covers [F.15](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-conventional), [F.16](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-in), [F.17](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-inout), [F.18](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-consume), [F.19](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-forward), [F.20](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-out) and [F.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-out-multi). "Cheap to copy" means a few machine words, such as an `int`, a `std::string_view` or a small aggregate. An expensive type taken by value and only read is what the unnecessary-value-parameter check reports ([F.16](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-in)).

## Exceptions

In-out parameters (`T&`) for objects the function genuinely modifies, such as a buffer it appends to; and coroutine parameters, which are taken by value (see coroutines).

## Compliant

- ```cpp
  struct Parsed { Header header; std::size_t consumed; };
  Parsed parse(std::span<const std::byte> input);
  void set_name(std::string name) { name_ = std::move(name); }
  ```

## Contradicting

- ```cpp
  void log(std::string message) { std::cout << message; }   // only reads the message
  void take(Widget&& w) { widgets_.push_back(w); }
  ```
- `bool parse(const std::vector<std::byte>& input, Header& header, std::size_t& consumed)`: results returned through out parameters.
