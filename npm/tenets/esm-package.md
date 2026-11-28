---
id: "@mintswarm/tenets:npm/esm-package"
statement: "Packages declare \"type\": \"module\"."
strength: "should"
---
## Rationale

Files are then ES modules by default, matching how the code is written; CommonJS stays the exception, named `.cjs`.

## Compliant

-
  ```json
  { "type": "module" }
  ```

## Contradicting

- No `type`, so `.js` files are CommonJS and ES `import` needs `.mjs` everywhere.
