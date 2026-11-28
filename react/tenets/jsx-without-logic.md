---
id: "@mintswarm/tenets:react/jsx-without-logic"
statement: "JSX holds no logic beyond conditionals and mapping; values are computed before the return."
strength: "should"
applies: { kind: ["code"] }
---
## Rationale

The markup stays readable as markup, and the logic is named and testable.

## Compliant

-
  ```tsx
  const label = formatDuration(job.elapsed);
  return <span>{label}</span>;
  ```

## Contradicting

-
  ```tsx
  return <span>{job.elapsed > 3600 ? `${Math.floor(job.elapsed / 3600)}h` : `${Math.round(job.elapsed / 60)}m`}</span>;
  ```
