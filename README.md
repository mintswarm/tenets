# mintswarm tenets

The tenet packs [mintswarm](https://github.com/mintswarm/mintswarm) provides. A tenet is one statement of how work should be done (design, planning, code, tests), with its rationale, the facts that show compliance or contradiction, and, where a script can decide it, a check. mintswarm uses tenets twice: as instructions for the agents that produce an artefact, and as lenses for the agents that review or judge it.

## Packs

The packs are declared in [`.mintswarm/tenets.yaml`](.mintswarm/tenets.yaml), the repository's export declaration, and addressed as `@mintswarm/tenets:<pack>`. A tenet's canonical id is `@mintswarm/tenets:<pack>/<slug>`. Packs are versioned separately, with tags named `<pack>/v<semver>`, such as `rust/v0.1.0`.

A repository enables packs in its mintswarm settings, pinned to a tag or a hash. mintswarm fetches them from here; they are never copied into the repository that uses them.

## Status

Design phase. The pack format is a working draft and changes as the first packs are written. The design is [mintswarm#705](https://github.com/mintswarm/mintswarm/issues/705).

## Licence

Licensed under the [Apache License, Version 2.0](LICENSE): tenet texts, examples and check scripts alike.
