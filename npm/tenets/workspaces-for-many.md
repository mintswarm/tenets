---
id: "@mintswarm/tenets:npm/workspaces-for-many"
statement: "A repository with more than one package uses the package manager's workspaces."
strength: "should"
---
## Rationale

Workspaces give one lockfile, one install and local links between packages, instead of several installs that drift apart.

## Compliant

- `pnpm-workspace.yaml` listing `apps/*` and `packages/*`, with one `pnpm-lock.yaml` at its root.

## Contradicting

- Two packages, each with its own lockfile, depending on each other through `file:` paths.
