---
id: "@mintswarm/tenets:cpp/rule-of-zero-or-five"
statement: "A class defines none of the destructor, copy and move operations, or it declares all five; it never defines some and leaves the rest implicit."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-special-member-functions"]
---
## Rationale

The five operations share one idea of what the object owns. Writing a destructor and forgetting the copy operations is how a class double-frees; members that manage themselves need none of them.

## Implications

Most classes hold members that already handle copying and destruction, and define none of the five. A class that owns something directly declares all five, with `= default` or `= delete` where that is what it means. Covers [C.20](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-zero), [C.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-five) and [C.22](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-matched).

## Compliant

- ```cpp
  struct Config {
      std::string name;
      std::vector<int> ports;
  };
  ```
- ```cpp
  class Handle {
  public:
      ~Handle();
      Handle(const Handle&) = delete;
      Handle& operator=(const Handle&) = delete;
      Handle(Handle&&) noexcept;
      Handle& operator=(Handle&&) noexcept;
  };
  ```

## Contradicting

- ```cpp
  class Buffer {
  public:
      ~Buffer() { delete[] data_; }
  private:
      char* data_;
  };
  ```
