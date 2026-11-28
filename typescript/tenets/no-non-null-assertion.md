---
id: "@mintswarm/tenets:typescript/no-non-null-assertion"
statement: "No non-null assertions (x!); narrow the value instead."
strength: "should"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["@typescript-eslint/no-non-null-assertion"] }
---
## Rationale

`x!` tells the compiler a value can't be null without checking, so a wrong assumption becomes a runtime crash far from its cause.

## Compliant

-
  ```ts
  const row = rows[0];
  if (row === undefined) throw new Error("no rows");
  use(row);
  ```

## Contradicting

-
  ```ts
  use(rows[0]!);
  ```
