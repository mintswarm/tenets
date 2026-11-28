---
id: "@mintswarm/tenets:typescript/narrow-lint-suppression"
statement: "A lint rule is suppressed only on its line, with eslint-disable-next-line <rule> -- <reason>."
strength: "should"
applies: { kind: ["code", "test"] }
---
## Rationale

A suppression scoped to one line and one rule can't hide new problems, and the reason tells the reviewer why the rule is wrong here.

## Compliant

-
  ```ts
  // eslint-disable-next-line @typescript-eslint/no-unsafe-assignment -- the SDK types this as any; validated below
  const raw = sdk.read();
  ```

## Contradicting

-
  ```ts
  /* eslint-disable */
  ```
-
  ```ts
  // eslint-disable-next-line
  const raw = sdk.read();
  ```
