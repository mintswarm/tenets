---
id: "@mintswarm/tenets:engineering/comments-current-state"
statement: "Write comments about the code as it is: what it does, why, the constraints it keeps and its known pitfalls. Leave how it came to be to version control and the tracker."
strength: "should"
applies:
  kind: ["code", "test"]
---
## Rationale

A comment is read beside the code it describes, every time someone reads that code. History in a comment is stale as soon as the next change lands, and nobody removes it, so a five-line function collects paragraphs about versions that no longer exist. Coding agents write such comments readily, because they narrate their own edit: "changed to", "now uses", "previously", "fixed the bug where". Commits, pull requests and issues already keep that history, with dates, authors and the discussion around it.

## Implications

Write each comment for a reader who never saw an earlier version of the code. When the code changes, edit its comment in place so that it describes the new state; never append to it.

A known pitfall is part of the current state and belongs in the comment: an easy misuse, an ordering that is not obvious, a case that looks safe and is not. State it as what to watch for now, not as the story of the bug that revealed it.

## Exceptions

- A comment may name an outside fact that makes the code look odd, such as an upstream bug or a protocol quirk, stated as a constraint that holds now, with a link where one exists.
- History has no exception, breaking behaviour changes included: they belong in the pull request description and the changelog.

## Compliant

- A retry explained by the constraint it answers.
  ```rust
  // The tracker answers 502 while a cold instance starts, so retry up to three times.
  ```
- A doc comment that states the function's contract: its inputs, its result and its errors.
- A pitfall stated as what to watch for.
  ```rust
  /// Call `flush` before dropping the writer: dropping it discards buffered records.
  ```

## Contradicting

- A comment that tells how the code changed.
  ```rust
  // Changed from a HashMap to a BTreeMap in #812 because the order mattered.
  ```
- A comment that compares the code with an earlier version.
  ```ts
  // Previously this polled every second; now it listens for events.
  ```
- A comment that records a fix: "Fixed: no longer panics on empty input."
- A pitfall told as a story: "We hit a deadlock here in March when two workers…"
- Code commented out and kept "for reference".
