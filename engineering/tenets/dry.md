---
id: "@mintswarm/tenets:engineering/dry"
statement: "Each piece of knowledge has one representation: logic, constants and data shapes are defined once and reused, not copied."
strength: "should"
---
## Rationale

A copy is a second place to change. The next fix lands in one copy and not the other, and the code now disagrees with itself. Coding agents copy readily, because pasting a working block is cheaper for them than finding the place it should live.

## Implications

Before writing a block, look for the one that already does it, and extend or reuse that. A third occurrence of the same logic is the cue to extract it (the rule of three).

## Exceptions

- Code that looks alike but changes for different reasons is not a duplicate; merging it couples things that should move apart. Don't abstract early, on the second occurrence or for a guessed future need.
- Tests may repeat setup when that keeps each test readable on its own.
- Generated code, and fixtures copied from a source on purpose, are not duplicates.

## Compliant

- A validation rule used by the API handler and the CLI lives in one function both call.
- A constant used in three modules is defined once and imported.

## Contradicting

- The same twenty-line parsing loop pasted into two modules, each since patched differently.
- A data shape declared twice, once per caller, with one copy missing a field.
- A default restated where it is used, rather than imported.
  ```ts
  const timeout = 30_000; // also in client.ts and worker.ts
  ```
