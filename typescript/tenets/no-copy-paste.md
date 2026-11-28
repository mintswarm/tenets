---
id: "@mintswarm/tenets:typescript/no-copy-paste"
statement: "No copied block of {{ min_tokens }} tokens or more; the repeated code is extracted and reused."
strength: "should"
applies: { kind: ["code", "test"] }
refines: "@mintswarm/tenets:engineering/dry"
check: { gate: "copy-paste" }
---
## Rationale

Coding agents writing TypeScript copy working blocks readily; the copy-paste detector finds what was pasted rather than reused, which is the most common way the general rule is broken.

## Implications

The threshold is the repository's (`min_tokens`, read from `.jscpd.json`). The detector's findings are a prompt to look, judged against the general tenet's exceptions: similar code that changes for different reasons stays apart.

## Exceptions

- Generated code and fixtures, which the repository's `.jscpd.json` ignores.

## Compliant

- The copy-paste gate reports nothing.
- A shared helper imported by the two components that needed the same formatting.

## Contradicting

- The same fetch-retry-parse block in three API clients.
- Two React components with identical forty-line form handlers.
