---
id: "@mintswarm/tenets:cpp/clang-tidy-clean"
statement: "clang-tidy is clean: no warnings from the repository's .clang-tidy checks or the checks this pack's tenets name."
strength: "should"
applies: { kind: ["code", "test"] }
check: { gate: "clang-tidy" }
---
## Rationale

A warning nobody fixes becomes noise that hides the next one. The checks this pack adds are the ones the Core Guidelines' rules map to directly.

## Implications

clang-tidy needs a compilation database: the build writes `compile_commands.json` (with CMake, `CMAKE_EXPORT_COMPILE_COMMANDS`), and the pack's `compile_commands_dir` parameter names the directory it is in, such as `build/debug` when each configuration has its own build tree. Agents run the gate before committing.

## Compliant

- The clang-tidy gate reports nothing.

## Contradicting

- Warnings left in place because they don't fail the build.
- A NOLINT or a `.clang-tidy` change that hides a warning instead of fixing it.
