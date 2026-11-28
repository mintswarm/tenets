---
id: "@mintswarm/tenets:react/minimal-lifted-state"
statement: "State is minimal and lives in the nearest common owner of the components that use it."
strength: "should"
applies: { kind: ["design", "code"] }
---
## Rationale

Minimal state has nothing to keep in step; state held lower than its users forces syncing, and state held higher re-renders more than it needs to.

## Compliant

- The selected job id held by the page that renders both the list and the detail pane.

## Contradicting

- The list and the detail pane each holding their own copy of the selection, synced through effects.
