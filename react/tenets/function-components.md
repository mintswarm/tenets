---
id: "@mintswarm/tenets:react/function-components"
statement: "Components are function components; no class components."
strength: "should"
applies: { kind: ["design", "code"] }
check: { gate: "lint", rules: ["react/prefer-stateless-function"] }
---
## Rationale

Hooks only work in function components, and every current React API is designed around them.

## Exceptions

- Error boundaries, which still need a class.

## Compliant

-
  ```tsx
  export function JobList({ jobs }: JobListProps) {
  ```

## Contradicting

-
  ```tsx
  export class JobList extends React.Component<JobListProps> {
  ```
