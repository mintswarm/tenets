---
id: "@mintswarm/tenets:typescript/formatter-formats"
statement: "The repository's formatter formats all TypeScript; nothing is formatted by hand or exempted from it."
strength: "should"
applies: { kind: ["code", "test"] }
check: { gate: "format" }
---
## Rationale

Formatting is never a review topic, and diffs show only real changes.

## Implications

Which formatter, and its settings, are the repository's choice (the `formatter` role, and the `max_width` parameter).

## Compliant

- The format gate passes.

## Contradicting

- A `// prettier-ignore` on a block that was only reflowed by hand.
- A file the formatter would rewrite.
