---
id: "@mintswarm/tenets:react/no-nested-components"
statement: "A component is never defined inside another component."
strength: "must"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["react/no-unstable-nested-components"] }
---
## Rationale

The inner component is a new type on every render, so React unmounts and remounts it each time, losing its state and focus.

## Compliant

- `JobRow` defined at module level and rendered by `JobList`.

## Contradicting

-
  ```tsx
  function JobList() {
    function JobRow() { … }
    return jobs.map(j => <JobRow key={j.id} />);
  }
  ```
