---
id: "@mintswarm/tenets:react/rules-of-hooks"
statement: "Hooks are called only at the top level of a component or a custom hook, never in conditions, loops or callbacks."
strength: "must"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["react-hooks/rules-of-hooks"] }
---
## Rationale

React matches hook state to calls by their order; a hook called conditionally shifts every later hook onto the wrong state.

## Compliant

-
  ```tsx
  const [open, setOpen] = useState(false);
  if (!job) return null;
  ```

## Contradicting

-
  ```tsx
  if (!job) return null;
  const [open, setOpen] = useState(false);
  ```
