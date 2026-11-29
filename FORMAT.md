# Pack format (draft)

mintswarm defines it. The Rust types in [`crates/domain/src/tenets`](https://github.com/mintswarm/mintswarm/tree/master/crates/domain/src/tenets) are the one definition, and the schemas are generated from them into [`api/schemas/tenets/v1/`](https://github.com/mintswarm/mintswarm/tree/master/api/schemas/tenets/v1), as JSON Schema 2020-12 written in YAML: `manifest.schema.yaml` for a repository's export declaration, `pack.schema.yaml`, `tenet.schema.yaml` for the front matter, and `settings.schema.yaml` for the tenets section of a repository's mintswarm settings.

`mintswarm-tenets validate [ROOT]` checks a repository against them, plus what a schema can't say: ids match their packs and files, gates use declared tools, parameters are declared and typed, tenets narrow their packs, the required sections are present, and a `self` import names an exported pack. This repository's CI installs it from a pinned mintswarm commit, with the toolchain mintswarm's `rust-toolchain.toml` pins there. To run it locally, use that toolchain too (`cargo install` doesn't read the source's `rust-toolchain.toml`):

```sh
cargo +1.89 install --locked --git https://github.com/mintswarm/mintswarm mintswarm-tenets
mintswarm-tenets validate .
```

A change to the format starts in mintswarm. The PR here that adapts the packs to it moves the pinned commit, `MINTSWARM_REV` in `.github/workflows/validate.yml`, in the same change.

## Export and import

A repository that hosts tenets **exports** them in `.mintswarm/tenets.yaml`, at that fixed path in every tenet source (a git commit, or the root of an https archive). A repository that uses tenets **imports** them in the `tenets` section of its `.mintswarm/config.yaml`.

```yaml
# .mintswarm/tenets.yaml
namespace: "@mintswarm/tenets"          # the @<org>/<repo> of every id in these packs
packs:
  rust: { path: "rust", intent: "public" }
```

- **`namespace`** is declared, not read from where the source was fetched, so a mirror, a fork or an archive serves the same ids. An import of `@org/repo:pack` is refused when the source's namespace is different.
- **`packs`** maps each pack's name to its directory. The pack's id is `<namespace>:<name>`, and its `pack.yaml` `id` is the name; the directory can be called anything and live anywhere in the repository.
- **`intent`** is what the author promises, not access control: anything in a public repository can be used.
  - `public`: ids stay stable, tags follow semver, tenets are deprecated before they are removed, and a strength is raised only in a minor or major release.
  - `internal`: no promise; the pack may change or go at any time. Another repository importing it gives a `reason` on the import entry, as for lowering a strength.
- **A repository's own packs** are imported with `from: self`, read at the job's base commit; the manifest gives their path, and intent doesn't apply.

## Conventions

A repository may keep its own instruction documents (`AGENTS.md`, `CONTRIBUTING.md`, `docs/conventions/`…) next to the tenets it imports. Its settings then name them and say which side wins where they disagree:

```yaml
tenets:
  conventions:
    paths: ["AGENTS.md", "docs/conventions/**"]
    precedence: "tenets"        # or "conventions"; required, no default
```

The order an agent follows is strict: the repository's tenet overrides, then the winner, then the other, then memories. The runner renders it into every stage's instructions. A stage never chooses between them: it follows the winner and reports each conflict it finds, so the owner can fix one side later.

## Layout

A pack's directory, wherever the manifest puts it:

```
<pack directory>/
  pack.yaml               # the pack's own description
  tenets/<slug>.md        # one tenet per file
  checks/                 # scripts the tenets' checks run, if any
```

## `pack.yaml`

| Field | Meaning |
| --- | --- |
| `id` | the pack's name, equal to its key in `.mintswarm/tenets.yaml` |
| `name` | display name |
| `description` | one paragraph |
| `applies` | defaults for every tenet in the pack, on the three axes (see below) |
| `parameters` | the repository's choices the pack depends on (see [Parameters](#parameters)) |
| `context` | lines rendered once, ahead of the pack's tenets, telling agents the repository's choices; they may use `{{ name }}` |
| `tools` | the tools the pack's gates and tenets need (see [Tools](#tools)) |
| `gates` | deterministic commands whose output checks interpret; each names the `tools` it `uses` |

## Parameters

A pack states what its language, framework or tools dictate. Choices that belong to the repository (formatting preferences, case style, layout, build system, where build output goes) are not tenets. A pack takes them as parameters, so agents are told them and checks can use them. A framework pack can still dictate style when its tool does: a pack for black states black's formatting, because black leaves no choice.

A pack's strengths are set for everyone who uses it: `must` only where the language, the framework or its tools leave no choice, or where breaking the tenet breaks other people's code; `should` for best practice. A repository can override a tenet's strength in its own settings, either way, or mark it `skip`. The check compares each override with the strength the tenet declares in the locked pack version: lowering a strength, and skipping, need a reason recorded with the override. A skipped tenet is not applied at all: it is not rendered to any stage, as an instruction or as a lens, and nothing is spent interpreting its check's results.

Gates and tenets are separate. A gate is deterministic code; whether it runs is the repository's gate configuration, not any tenet's. A tenet's check interprets a gate's results: it names the gate and the SARIF rule ids that are about it. Skipping a tenet drops its rule ids from what is interpreted, reported and judged. Choices of the repository's own belong in its local tenets.

A parameter's value comes from the repository whenever the repository already records it, so it is never maintained in two places:

```yaml
parameters:
  - name: "max_width"
    type: "integer"
    derive:
      - { file: "rustfmt.toml", format: "toml", key: "max_width" }
      - { file: ".rustfmt.toml", format: "toml", key: "max_width" }
    default: 100            # the tool's own default, used when no source has the key
```

- `derive` is an ordered list of sources. Each one names a file, its format (`toml`, `yaml`, `json`, `ini`) and a key path. The first source that exists and has the key gives the value.
- The file is looked up first in the root directory of each selected component whose profile the pack's `applies.system` matches, then at the repository root: a package outside the root keeps its own `package.json` and formatter config, and those describe the code the tenets govern. Components that give different values are a problem, not a choice.
- `default` applies when no source has the value. For a tool setting it is the tool's own default, so the parameter reflects what the tool actually does.
- A parameter without `derive` is one the repository records nowhere else. Its value is set in the repository's pack reference, or the `default` applies.
- A repository that sets a value for a derivable parameter in its pack reference fails the pack check. The file is the single source.
- The runner resolves parameters from the trusted tree at the job's base commit and records the values in the output's pin record. The plane's check resolves them the same way.

## Tools

A pack declares the tools it needs, so the runner can probe for them before a job starts, scaffolding knows what to install, and a skipped tenet whose tool nothing else needs doesn't have to be installed.

```yaml
tools:
  - { id: "typescript", package: { npm: "typescript" } }
  - id: "eslint"
    package: { npm: "eslint" }
    with: [{ npm: "typescript-eslint" }, { npm: "@microsoft/eslint-formatter-sarif" }]
    minimum: "9"
  - id: "formatter"                   # a role that interchangeable tools fill
    choices:
      prettier: { package: { npm: "prettier" } }
      biome: { package: { npm: "@biomejs/biome" } }
gates:
  - { id: "lint", run: "eslint . --format @microsoft/eslint-formatter-sarif", output: "sarif", uses: ["eslint"] }
  - { id: "format", run: { prettier: "prettier --check .", biome: "biome format ." }, output: "text", uses: ["formatter"] }
```

- A tool's `package` says how it is installed and found: an `npm` or `cargo` package, a `rustup` component, or a `binary` on `PATH`. `with` lists companion packages (plugins, presets, report formatters).
- **Versions are the repository's**, read from its lockfile or manifest. A pack may state a `minimum` where a tenet relies on a feature.
- **A role** (`choices`) is a slot that interchangeable tools fill. The choice in use is the one whose package the repository depends on or has installed; exactly one must be. A gate that uses a role gives one command per choice.
- A gate names the tools it runs (`uses`), and tenets reach tools only through their check's gate.

### What a gate returns

- **Exit status:** 0 means clean, 1 means the gate ran and found problems, anything else means the gate itself failed (a missing tool, a crash), which is reported as such rather than as findings.
- **Report:** a `sarif` gate writes SARIF to stdout, unless it names a `report` file, which may use `${TMPDIR}`, the job's own temporary directory. A `text` gate's output is read as a whole: its tenets map to the gate's result, not to rule ids.
- A gate that uses a role gives one command per choice, always; a single command for a role is refused.

## Generic tenets and their checks

A tenet that holds whatever the language (DRY, for one) is written once, in a language-neutral pack such as `engineering`, without a check. The tools that can check it differ by language, and many languages have none, so each language pack that can check it **refines** it with a tenet of its own that carries the check: `typescript/no-copy-paste` refines `engineering/dry` through jscpd. The generic tenet states the rule and its exceptions once; the refinements add the threshold and the tool.

## A tenet: `tenets/<slug>.md`

YAML front matter, then Markdown sections.

```yaml
id: "<namespace>:<pack>/<slug>"         # canonical; the namespace from the manifest, the pack and the file name
statement: "One line, imperative."       # what gets injected; may use {{ parameters }} for variants
strength: "must"                         # must | should | may
applies:                                 # per field, replaces and narrows the pack's; a field left out keeps the pack's
  kind: ["code"]                         # design, plan, decomposition, code, test, docs, pr
  system: { lang: ["rust"] }                # dimensions: lang, tier, runtime, framework, engine…
  paths: ["**/*.rs"]
refines: "@mintswarm/tenets:<pack>/<slug>"   # optional: a more general tenet this one makes concrete
check:                                   # optional
  gate: "clippy"                         # a gate of the pack
  rules: ["clippy::unwrap_used"]         # SARIF ruleIds that map to this tenet
```

Sections, in this order:

- `## Rationale`: why it holds.
- `## Implications`: what following it costs or requires.
- `## Exceptions`: cases it doesn't cover. Omitted when there are none.
- `## Compliant` and `## Contradicting`: facts. Each is a list item, with an optional fenced example underneath. A fenced example's info string is its language, then `path=<path>` when the path matters. When the tenet has a check, the check must flag every contradicting example and pass every compliant one.

## Applicability

A tenet applies to a piece of work when it matches on each of the three axes (kind, target system, domain), and its `paths` filter, if any, matches the work's paths. `paths` is a filter, not an axis.

A stage renders for a selection: the kinds it produces or judges, the work item's components, and the paths it touches. The consuming repository declares each component's target system and domains (in mintswarm, `components.<name>.system` and `domain` in `.mintswarm/config.yaml`), and the selection's profile is the union of its components': a work item spanning a Rust crate and a React app has `lang: [rust, ts]`. The components are the ones the work item names, plus those whose paths it touches.

- **`kind` decides which stages a tenet reaches.** A stage often covers several kinds (implementation writes code, tests, docs and its commit and PR text), and a tenet reaches it when its kinds share one with the stage's. A tenet whose kinds don't include `design` never reaches a design; most tenets about files say `code` or `plan`.
- **Target system and domain match exactly:** every dimension the tenet names shares a value with the profile's, and its domains, if any, share one with the profile's. A dimension or domain the profile lacks matches nothing the tenet names, so a `lang: [rust]` tenet never reaches a component that declares no `lang`.
- **`paths` narrows only artefacts that have paths:** for code and tests, the files the change touches; for a plan, its footprint's entries, matched as names, whether or not the files exist yet, and an entry that is itself a glob (`crates/runner/**`) is expanded over the repository's files first. For a design, a decomposition and other artefacts without paths, `paths` is not consulted, and the kind and the other axes decide.
- **A tenet's paths name the files it governs**, never the files they produce: a tenet about where build output goes governs the build configuration, because output never appears in a diff or a footprint.

- **Pack and tenet:** a field the tenet's `applies` gives replaces the pack's field of the same name, and must be narrower where the pack gives one: its kinds are among the pack's, and each system dimension's values are among the pack's for that dimension. A field the tenet leaves out keeps the pack's.
- **An axis given nowhere** matches anything.
- **Still open:** whether system values need hierarchy or wildcards (`ts` within `js`, say); exact matching has sufficed so far.
