---
id: "@mintswarm/tenets:typescript/lint-clean"
statement: "ESLint is clean with type-aware rules: @eslint/js recommended and typescript-eslint's strictTypeChecked and stylisticTypeChecked."
strength: "should"
applies: { kind: ["code", "test"] }
check: { gate: "lint" }
---
## Rationale

Type-aware rules catch what the compiler allows but is almost always a bug: floating promises, unsafe `any` flows, unnecessary conditions.

## Compliant

- The lint gate reports nothing.

## Contradicting

- A lint config with only `recommended`, without type information.
- Warnings left in place because they don't fail the build.
