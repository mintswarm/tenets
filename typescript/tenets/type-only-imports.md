---
id: "@mintswarm/tenets:typescript/type-only-imports"
statement: "Types are imported with import type, enforced by verbatimModuleSyntax."
strength: "should"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["@typescript-eslint/consistent-type-imports"] }
---
## Rationale

Bundlers and other compilers that see one file at a time can then drop type imports safely, and an import that is only a type never pulls in a module's side effects.

## Compliant

-
  ```ts
  import type { Job } from "./job.js";
  ```

## Contradicting

-
  ```ts
  import { Job } from "./job.js"; // used only as a type
  ```
