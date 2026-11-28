---
id: "@mintswarm/tenets:react/effects-synchronise"
statement: "Effects only synchronise with systems outside React, and each cleans up what it sets up."
strength: "should"
applies: { kind: ["design", "code"] }
---
## Rationale

An effect runs after render, possibly twice in development; using it for anything but syncing with the outside world adds a render, and one that doesn't clean up leaks subscriptions and timers.

## Compliant

-
  ```tsx
  useEffect(() => {
    const id = setInterval(poll, 5_000);
    return () => clearInterval(id);
  }, [poll]);
  ```

## Contradicting

- An effect that computes a value from props and stores it in state.
- A subscription opened in an effect with no cleanup.
