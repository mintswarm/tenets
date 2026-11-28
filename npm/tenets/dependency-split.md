---
id: "@mintswarm/tenets:npm/dependency-split"
statement: "dependencies hold what the code needs at run time; everything used only to build, test or lint is a devDependency."
strength: "should"
---
## Rationale

Consumers and production installs get only what runs; build tools in `dependencies` bloat every install and widen the supply chain.

## Compliant

- `react` in `dependencies`, `vitest` and `typescript` in `devDependencies`.

## Contradicting

- `eslint` in `dependencies`.
- A runtime library in `devDependencies`, which a production install leaves out.
