---
id: "@mintswarm/tenets:cpp/core-guidelines"
statement: "Design and code follow the C++ Core Guidelines where this pack says nothing more specific; a review that departs from or invokes them cites the rule id."
strength: "should"
applies: { kind: ["design", "plan", "code", "test"] }
---
## Rationale

The guidelines are the most widely shared statement of modern C++ practice. This pack makes a few dozen of them concrete and checkable; the rest still describe what reviewers expect, and a rule id is a short, unambiguous way to say which expectation is meant.

## Implications

Reviewers judge against <https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines> and cite rules by id, such as [R.11](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-newdelete). Rules still marked as drafts in the guidelines, the naming and layout suggestions (NL), and the guidelines' support library (GSL) are not expected unless the repository adopts them.

## Exceptions

Where a repository's own conventions or this pack's tenets say otherwise, they win.

## Compliant

- A review finding that says why a raw `new` should be `std::make_unique`, citing [R.11](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#rr-newdelete).

## Contradicting

- A design that hands ownership around in raw pointers and explains it as a matter of taste.
