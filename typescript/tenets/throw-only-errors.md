---
id: "@mintswarm/tenets:typescript/throw-only-errors"
statement: "Only Error objects, or subclasses of Error, are thrown."
strength: "must"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["@typescript-eslint/only-throw-error"] }
---
## Rationale

An `Error` carries a stack and a message every handler can rely on; a thrown string or object leaves `catch` blocks guessing.

## Compliant

-
  ```ts
  throw new ConfigError(`unknown key ${key}`);
  ```

## Contradicting

-
  ```ts
  throw "unknown key";
  ```
-
  ```ts
  throw { code: 404 };
  ```
