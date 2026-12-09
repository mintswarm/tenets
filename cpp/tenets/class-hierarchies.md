---
id: "@mintswarm/tenets:cpp/class-hierarchies"
statement: "A polymorphic base has a public virtual or a protected non-virtual destructor, suppresses public copying, overriding functions say override or final, never a redundant virtual, and no object is sliced by copying it into a base value."
strength: "should"
applies: { kind: ["code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["cppcoreguidelines-explicit-virtual-functions", "cppcoreguidelines-slicing", "cppcoreguidelines-virtual-class-destructor", "hicpp-use-override", "modernize-use-override"]
---
## Rationale

Deleting a derived object through a base pointer without a virtual destructor is undefined behaviour; copying a polymorphic object by value slices it; and an override that silently stops overriding when the base changes is a bug the compiler could have caught.

## Implications

Covers [C.35](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-dtor-virtual), [C.67](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rc-copy-virtual), [C.128](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rh-override), [C.145](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rh-poly) and [ES.63](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#res-slice). Polymorphic objects are passed by reference or pointer, and cloned with a virtual `clone` where copies are needed.

## Compliant

- ```cpp
  class Shape {
  public:
      virtual ~Shape() = default;
      Shape(const Shape&) = delete;
      Shape& operator=(const Shape&) = delete;
      Shape(Shape&&) = delete;
      Shape& operator=(Shape&&) = delete;
      virtual double area() const = 0;
  protected:
      Shape() = default;
  };
  class Circle final : public Shape {
  public:
      double area() const override;
  };
  ```

## Contradicting

- ```cpp
  class Shape {
  public:
      virtual double area() const = 0;
  };
  class Circle : public Shape {
  public:
      virtual double area() const;
  };
  ```
