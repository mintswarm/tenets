---
id: "@mintswarm/tenets:npm/local-tools"
statement: "Tools run from the project's own node_modules, never from a global install."
strength: "should"
---
## Rationale

A global tool is whatever version happens to be on the machine; the project's own is the one its lockfile pins, the same in every checkout and in CI.

## Compliant

- `pnpm exec eslint .`, or `./node_modules/.bin/eslint .`, or a `package.json` script.

## Contradicting

- `npm install -g typescript` in a setup step, then `tsc` from `PATH`.
- `npx some-tool` for a tool that isn't a dependency, fetching whatever is newest.
