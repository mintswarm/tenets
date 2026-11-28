---
id: "@mintswarm/tenets:typescript/literal-unions-over-enums"
statement: "Use unions of string literals, not enum."
strength: "should"
applies: { kind: ["design", "code"] }
---
## Rationale

String literal unions are plain types that vanish at compile time and compare as strings; `enum` emits runtime code, numeric enums accept any number, and both clash with `verbatimModuleSyntax` and type-only builds.

## Compliant

-
  ```ts
  type Strength = "must" | "should" | "may";
  ```

## Contradicting

-
  ```ts
  enum Strength { Must, Should, May }
  ```
