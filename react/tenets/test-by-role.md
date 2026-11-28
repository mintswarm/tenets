---
id: "@mintswarm/tenets:react/test-by-role"
statement: "Component tests exercise rendered output and user events, querying by role and accessible name, never internals."
strength: "should"
applies: { kind: ["test"] }
---
## Rationale

Tests then check what a user sees and does, survive refactoring, and fail when the component stops being accessible.

## Compliant

-
  ```tsx
  await user.click(screen.getByRole("button", { name: "Approve" }));
  expect(screen.getByRole("status")).toHaveTextContent("Approved");
  ```

## Contradicting

- A test reading a component's state or calling its handler directly.
- Queries by CSS class or test id where a role and name exist.
