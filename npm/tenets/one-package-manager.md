---
id: "@mintswarm/tenets:npm/one-package-manager"
statement: "One package manager, declared in package.json's packageManager field, and only its lockfile is present."
strength: "must"
---
## Rationale

Two package managers resolve the same ranges differently, so two lockfiles mean two dependency trees, and whichever runs last wins. The `packageManager` field lets Corepack pick the right one and version everywhere.

## Implications

Install, add and run commands use the declared manager (`{{ package_manager }}`), never another one.

## Compliant

-
  ```json
  { "packageManager": "pnpm@10.12.1" }
  ```
- Only `pnpm-lock.yaml` beside it.

## Contradicting

- `package-lock.json` and `pnpm-lock.yaml` both committed.
- No `packageManager` field, so each machine uses whatever is installed.
