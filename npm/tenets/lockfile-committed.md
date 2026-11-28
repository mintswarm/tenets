---
id: "@mintswarm/tenets:npm/lockfile-committed"
statement: "The package manager's lockfile is committed and installs use it frozen."
strength: "must"
---
## Rationale

The lockfile is what makes an install reproducible; without it, a range in `package.json` picks up a new release on the next install.

## Implications

CI installs with the frozen form (`npm ci`, `pnpm install --frozen-lockfile`, `yarn install --immutable`), so a lockfile out of step fails rather than being rewritten.

## Compliant

- `pnpm-lock.yaml` is tracked, and CI runs `pnpm install --frozen-lockfile`.

## Contradicting

- The lockfile listed in `.gitignore`.
- CI running a plain `npm install`, which may change the lockfile.
