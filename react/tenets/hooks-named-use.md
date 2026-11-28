---
id: "@mintswarm/tenets:react/hooks-named-use"
statement: "A custom hook is a function whose name starts with use followed by a capital letter."
strength: "must"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["react-hooks/rules-of-hooks"] }
---
## Rationale

The name is how React's tooling, and readers, know the rules of hooks apply to the function.

## Compliant

-
  ```ts
  export function useJobStatus(id: string) {
  ```

## Contradicting

-
  ```ts
  export function jobStatus(id: string) { const [s] = useState(); … }
  ```
