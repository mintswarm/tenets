---
id: "@mintswarm/tenets:react/components-pascal-case"
statement: "Components are named in PascalCase."
strength: "must"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["react/jsx-pascal-case"] }
---
## Rationale

JSX treats a lower-case tag as an HTML element, so a lower-case component isn't rendered as a component at all.

## Compliant

-
  ```tsx
  function JobList() {}
  <JobList />
  ```

## Contradicting

-
  ```tsx
  function jobList() {}
  <jobList />
  ```
