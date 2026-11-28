---
id: "@mintswarm/tenets:typescript/named-exports"
statement: "Modules use named exports, not default exports, except where a tool requires a default."
strength: "may"
applies: { kind: ["code"] }
---
## Rationale

A named export has one name everywhere it is imported, so renames and searches find every use.

## Exceptions

- Frameworks and tools that load a module's default export (route files, config files, lazy-loaded components).

## Compliant

-
  ```ts
  export function JobList() {}
  ```

## Contradicting

-
  ```ts
  export default function () {}
  ```
