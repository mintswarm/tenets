---
id: "@mintswarm/tenets:react/complete-dependencies"
statement: "Hook dependency arrays list every value the hook reads, and the lint rule is never silenced."
strength: "should"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["react-hooks/exhaustive-deps"] }
---
## Rationale

A missing dependency leaves the hook working with stale values, a bug that only shows when that value changes.

## Compliant

-
  ```tsx
  useEffect(() => { load(id); }, [id, load]);
  ```

## Contradicting

-
  ```tsx
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => { load(id); }, []);
  ```
