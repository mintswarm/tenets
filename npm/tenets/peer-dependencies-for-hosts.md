---
id: "@mintswarm/tenets:npm/peer-dependencies-for-hosts"
statement: "A library declares the framework or host it plugs into as a peerDependency, not a dependency."
strength: "should"
---
## Rationale

The application then provides one copy of the host; a library bundling its own copy of React or ESLint breaks at run time with two instances.

## Exceptions

- Applications, which are never depended on, have no peers.

## Compliant

-
  ```json
  { "peerDependencies": { "react": ">=18" }, "devDependencies": { "react": "19.2.0" } }
  ```

## Contradicting

- An ESLint plugin listing `eslint` in `dependencies`.
