---
id: "@mintswarm/tenets:typescript/readonly-data"
statement: "Data that isn't mutated is typed readonly: readonly properties, readonly T[], ReadonlyMap and ReadonlySet."
strength: "may"
applies: { kind: ["code"] }
---
## Rationale

The compiler then stops accidental mutation of shared data, and a signature says whether a function changes what it is given.

## Compliant

-
  ```ts
  function total(items: readonly Item[]): number {
  ```

## Contradicting

-
  ```ts
  function total(items: Item[]): number { items.sort(byPrice); … }
  ```
