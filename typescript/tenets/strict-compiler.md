---
id: "@mintswarm/tenets:typescript/strict-compiler"
statement: "tsconfig.json enables strict, and no file or override relaxes it."
strength: "must"
applies: { kind: ["code"], paths: ["**/tsconfig*.json", "**/*.ts", "**/*.tsx"] }
check: { gate: "typecheck" }
---
## Rationale

Without `strict`, the compiler lets `null`, implicit `any` and unchecked `this` through, and the types stop describing what the code does.

## Implications

New code compiles under the strict flags from the start; a file that can't is fixed, not exempted.

## Compliant

-
  ```json
  { "compilerOptions": { "strict": true } }
  ```

## Contradicting

- `"strict": false`, or `strict` on with `strictNullChecks: false` beside it.
- A `// @ts-nocheck` at the top of a file.
- A separate `tsconfig` for some directory that turns `strict` off.
