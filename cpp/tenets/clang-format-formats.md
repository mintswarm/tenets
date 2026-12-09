---
id: "@mintswarm/tenets:cpp/clang-format-formats"
statement: "clang-format formats every C++ file with the repository's .clang-format; nothing is formatted by hand or fenced off with clang-format off."
strength: "must"
applies: { kind: ["code", "test"] }
check: { gate: "clang-format" }
---
## Rationale

Formatting is never a review topic, and diffs show only real changes. The style itself is the repository's choice, recorded in its `.clang-format`.

## Implications

Agents run `clang-format -i` on the files they change before committing.

## Exceptions

`// clang-format off` around a table whose alignment carries meaning, such as a lookup table laid out as a grid.

## Compliant

- The format gate exits 0.

## Contradicting

- A file the format gate would rewrite.
- `// clang-format off` around an ordinary function.
