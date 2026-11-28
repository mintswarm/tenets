---
id: "@mintswarm/tenets:react/no-state-mutation"
statement: "State is replaced, never mutated; an update that depends on the previous value uses the updater form."
strength: "must"
applies: { kind: ["code"] }
---
## Rationale

React decides to re-render by identity, so a mutated object looks unchanged and the screen goes stale; the updater form avoids lost updates when several are batched.

## Compliant

-
  ```tsx
  setJobs(prev => [...prev, job]);
  ```

## Contradicting

-
  ```tsx
  jobs.push(job);
  setJobs(jobs);
  ```
