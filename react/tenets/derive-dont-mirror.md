---
id: "@mintswarm/tenets:react/derive-dont-mirror"
statement: "Values computable from props or state are derived during render, not mirrored into state."
strength: "should"
applies: { kind: ["code"] }
---
## Rationale

A mirrored copy is a second source that falls out of step with the first; deriving it keeps one source and one render.

## Compliant

-
  ```tsx
  const done = jobs.filter(j => j.state === "done");
  ```

## Contradicting

-
  ```tsx
  const [done, setDone] = useState<Job[]>([]);
  useEffect(() => setDone(jobs.filter(j => j.state === "done")), [jobs]);
  ```
