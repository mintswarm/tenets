---
id: "@mintswarm/tenets:typescript/catch-unknown"
statement: "A caught error is unknown and is narrowed before it is used."
strength: "should"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["@typescript-eslint/use-unknown-in-catch-callback-variable"] }
---
## Rationale

Anything can be thrown, so the caught value's type is genuinely unknown; reading `.message` without a check fails on the cases that matter.

## Implications

`useUnknownInCatchVariables`, part of `strict`, covers `catch` clauses; the lint rule covers promise `.catch` callbacks.

## Compliant

-
  ```ts
  } catch (error: unknown) {
    const message = error instanceof Error ? error.message : String(error);
  ```

## Contradicting

-
  ```ts
  promise.catch((error: any) => log(error.message));
  ```
