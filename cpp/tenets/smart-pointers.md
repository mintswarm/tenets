---
id: "@mintswarm/tenets:cpp/smart-pointers"
statement: "Smart pointers say who owns: unique_ptr by default, shared_ptr only for real shared ownership, made with make_unique and make_shared; a function that doesn't change ownership takes T& or T*, not the smart pointer."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
check:
  gate: "clang-tidy"
  rules: ["modernize-make-unique", "modernize-make-shared"]
---
## Rationale

The pointer type is the documentation of ownership. `shared_ptr` everywhere hides who decides an object's lifetime and costs an atomic count on every copy; a parameter of smart-pointer type claims a say in ownership the function doesn't need.

## Implications

Covers [R.20](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-owner), [R.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-unique), [R.22](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-make_shared), [R.23](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-make_unique), [R.24](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-weak_ptr), [R.30](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-smartptrparam), [R.32](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-uniqueptrparam), [R.33](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-reseat), [R.34](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-sharedptrparam-owner), [R.36](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-sharedptrparam-const), [R.37](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-smartptrget), [F.7](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-smart), [F.26](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-unique_ptr) and [F.27](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rf-shared_ptr). A cycle of `shared_ptr` is broken with `weak_ptr`.

## Compliant

- ```cpp
  void render(const Scene& scene);                     // uses it, owns nothing
  void adopt(std::unique_ptr<Node> child);             // takes ownership
  auto node = std::make_unique<Node>("root");
  ```

## Contradicting

- ```cpp
  auto node = std::unique_ptr<Node>(new Node("root"));
  auto scene = std::shared_ptr<Scene>(new Scene());
  ```
- `void render(const std::shared_ptr<Scene>& scene)` for a function that only reads the scene.
