---
id: "@mintswarm/tenets:typescript/exhaustive-switch"
statement: "A switch over a union handles every member, with a default that assigns the value to never."
strength: "should"
applies: { kind: ["code"] }
check: { gate: "lint", rules: ["@typescript-eslint/switch-exhaustiveness-check"] }
---
## Rationale

When a member is added to the union, the compiler then points at every switch that has to handle it, instead of the new case falling through silently.

## Compliant

-
  ```ts
  switch (state.kind) {
    case "idle": return null;
    case "running": return <Spinner />;
    default: {
      const unreachable: never = state;
      throw new Error(`Unhandled: ${String(unreachable)}`);
    }
  }
  ```

## Contradicting

- A `switch` with a `default` that returns a fallback, so a new member compiles and is mishandled.
