---
id: "@mintswarm/tenets:typescript/stricter-index-and-optional"
statement: "tsconfig.json also enables noUncheckedIndexedAccess and exactOptionalPropertyTypes."
strength: "should"
applies: { kind: ["code"], paths: ["**/tsconfig*.json"] }
check: { gate: "typecheck" }
---
## Rationale

`strict` still treats `array[i]` as always present and lets `undefined` be assigned to an optional property. These two flags close those holes, which is where runtime `undefined` errors come from.

## Compliant

-
  ```json
  { "compilerOptions": { "strict": true, "noUncheckedIndexedAccess": true, "exactOptionalPropertyTypes": true } }
  ```

## Contradicting

- `strict` alone, with `items[0].name` compiling although `items` may be empty.
