---
id: "@mintswarm/tenets:npm/private-unless-published"
statement: "A package that isn't meant to be published sets \"private\": true."
strength: "should"
---
## Rationale

The registry then refuses an accidental `publish`, which would otherwise expose internal code under whatever name the package has.

## Compliant

-
  ```json
  { "name": "@acme/web", "private": true }
  ```

## Contradicting

- An application's `package.json` without `private`, one mistyped command away from the public registry.
