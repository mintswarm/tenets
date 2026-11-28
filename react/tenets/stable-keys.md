---
id: "@mintswarm/tenets:react/stable-keys"
statement: "List keys are stable values from the data, never array indices."
strength: "should"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["react/no-array-index-key"] }
---
## Rationale

React matches list items by key; an index key moves state to the wrong item when the list is reordered, filtered or prepended.

## Exceptions

- A static list that is never reordered or filtered.

## Compliant

-
  ```tsx
  jobs.map(job => <JobRow key={job.id} job={job} />)
  ```

## Contradicting

-
  ```tsx
  jobs.map((job, i) => <JobRow key={i} job={job} />)
  ```
