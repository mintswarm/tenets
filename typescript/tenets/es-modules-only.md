---
id: "@mintswarm/tenets:typescript/es-modules-only"
statement: "Code is ES modules: no namespaces and no require."
strength: "should"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["@typescript-eslint/no-namespace", "@typescript-eslint/no-require-imports"] }
---
## Rationale

ES modules are the standard module system for browsers and Node; namespaces and `require` predate it and defeat tree shaking and static analysis.

## Compliant

-
  ```ts
  import { parse } from "./parse.js";
  export function load() {}
  ```

## Contradicting

-
  ```ts
  namespace Util { export const x = 1; }
  ```
-
  ```ts
  const fs = require("node:fs");
  ```
