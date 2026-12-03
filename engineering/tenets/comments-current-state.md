---
id: "@mintswarm/tenets:engineering/comments-current-state"
statement: "Comments describe the code as it is: what it does, why, the constraints it keeps and its known pitfalls. How it came to be lives in version control and the tracker."
strength: "should"
---
## Rationale

A comment is read next to the code it describes, every time. History in a comment goes stale the moment the next change lands and is never removed, so a short function collects paragraphs about versions that no longer exist. Coding agents write it readily, because they narrate their own edit ("changed to", "now uses", "previously", "fixed the bug where"). Commits, PRs and issues already keep that history with dates and authors.

## Implications

Write the comment for a reader who never saw the earlier version. When code changes, edit its comment in place to describe the new state; never append to it. A known pitfall (an easy misuse, a non-obvious ordering, a case that looks safe and is not) is part of the current state and belongs in the comment, stated as what to watch for now, not as the story of the bug that revealed it.

## Exceptions

None for history.

- A comment may name an outside fact that makes the code look odd (an upstream bug, a protocol quirk), stated as a present constraint, with a link where one exists.
- Breaking behaviour changes belong in the PR description and the changelog, not in comments.

## Compliant

- A retry explained by the constraint it keeps.
  ```rust
  // Retries three times: the tracker returns 502 on cold starts.
  ```
- A doc comment stating the function's contract.
- A known pitfall, stated as what to watch for now.
  ```rust
  // Pitfall: call `flush` before dropping the writer; drop does not flush.
  ```

## Contradicting

- A comment telling how the code changed.
  ```rust
  // Changed from a HashMap to a BTreeMap in #812 because order mattered.
  ```
- "Previously this used polling; now it is event-driven."
- "Fixed: no longer panics on empty input."
- "We hit a deadlock here in March when two workers…"
- "TODO(old): the v1 path was removed."
- Commented-out code kept "for reference".
