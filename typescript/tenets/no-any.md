---
id: "@mintswarm/tenets:typescript/no-any"
statement: "No any: outside data is typed unknown and narrowed with type guards or a schema."
strength: "should"
applies: { kind: ["code", "test"] }
check: { gate: "lint", rules: ["@typescript-eslint/no-explicit-any", "@typescript-eslint/no-unsafe-assignment", "@typescript-eslint/no-unsafe-member-access", "@typescript-eslint/no-unsafe-call", "@typescript-eslint/no-unsafe-return", "@typescript-eslint/no-unsafe-argument"] }
---
## Rationale

`any` switches type checking off for everything it touches, and spreads through assignments. `unknown` keeps the check: the value has to be narrowed before it is used.

## Compliant

-
  ```ts
  const body: unknown = await response.json();
  const job = JobSchema.parse(body);
  ```

## Contradicting

-
  ```ts
  const job: any = await response.json();
  job.steps.forEach(run);
  ```
