# Pack format (draft)

## Layout

```
<pack>/
  pack.yaml               # the manifest
  principles/<slug>.md    # one principle per file
  checks/                 # scripts the principles' checks run, if any
```

## `pack.yaml`

| Field | Meaning |
| --- | --- |
| `id` | the pack's name, equal to the directory name |
| `name` | display name |
| `description` | one paragraph |
| `applies` | defaults for every principle in the pack, on the three axes (see below) |
| `parameters` | values a repository chooses when it enables the pack; principles use them as `{{ name }}` |
| `gates` | commands whose SARIF output checks refer to |

## A principle: `principles/<slug>.md`

YAML front matter, then Markdown sections.

```yaml
id: "@mintswarm/tenets:<pack>/<slug>"   # canonical; equals the pack and the file name
statement: "One line, imperative."       # what gets injected; may use {{ parameters }}
strength: "must"                         # must | should | may
applies:                                 # narrows the pack's defaults; an axis left out keeps them
  kind: ["code"]                         # design, plan, decomposition, code, test, docs, pr
  system: { lang: ["rust"] }
  paths: ["**/*.rs"]
refines: "@mintswarm/tenets:<pack>/<slug>"   # optional: a more general principle this one makes concrete
check:                                   # optional
  gate: "clippy"                         # a gate of the pack
  rules: ["clippy::unwrap_used"]         # SARIF ruleIds that map to this principle
```

Sections, in this order:

- `## Rationale`: why it holds.
- `## Implications`: what following it costs or requires.
- `## Exceptions`: cases it doesn't cover. Omitted when there are none.
- `## Compliant` and `## Contradicting`: facts. Each is a list item, with an optional fenced example underneath. A fenced example's info string is its language, then `path=<path>` when the path matters. When the principle has a check, the check must flag every contradicting example and pass every compliant one.
