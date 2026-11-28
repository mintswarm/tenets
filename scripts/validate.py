#!/usr/bin/env python3
"""Validate the tenet packs a repository exports, and its tenets imports.

    uv run --no-project --with jsonschema==4.23.0 --with pyyaml==6.0.2 scripts/validate.py [ROOT]

ROOT is the repository to check, this one by default. The schemas are always
this script's own, in schemas/ next to it.

Reads ROOT/.mintswarm/tenets.yaml, the export declaration, against
schemas/manifest.schema.yaml. For each pack it declares: the pack.yaml against
schemas/pack.schema.yaml, and each tenets/<slug>.md front matter against
schemas/tenet.schema.yaml. Then what a schema can't say: the pack's directory
is inside ROOT, its id is its key in the manifest, a tenet's id is
<namespace>:<pack>/<slug>, its check names a gate of the pack, every
{{ parameter }} it uses is declared, and its body has the Rationale, Compliant
and Contradicting sections. A ROOT without the manifest exports nothing.

When ROOT/.mintswarm/config.yaml has a tenets section, the import configuration,
it is checked against schemas/settings.schema.yaml; a self import must name a
pack the manifest exports. Checks that need another repository's packs (an
override names a tenet the pack has, a lowered strength or an internal import
gives a reason) are not made here.

The example settings in schemas/examples/ are checked too when ROOT is this
repository. Exit 0 when everything holds, 1 with one line per problem otherwise.
CI runs it on every pull request and push to master
(.github/workflows/validate.yml).
"""
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

HERE = Path(__file__).resolve().parent.parent
SCHEMAS = HERE / "schemas"
MANIFEST = Path(".mintswarm") / "tenets.yaml"
CONFIG = Path(".mintswarm") / "config.yaml"
PARAM = re.compile(r"\{\{\s*([a-z][a-z0-9_]*)\s*\}\}")
REQUIRED_SECTIONS = ("Rationale", "Compliant", "Contradicting")


def load_schemas():
    schemas = {}
    for path in sorted(SCHEMAS.glob("*.schema.yaml")):
        schemas[path.name] = yaml.safe_load(path.read_text(encoding="utf-8"))
    registry = Registry().with_resources(
        (s["$id"], Resource.from_contents(s)) for s in schemas.values()
    )
    return {
        name: Draft202012Validator(s, registry=registry) for name, s in schemas.items()
    }


def schema_errors(validator, data, where):
    return [
        f"{where}: {'/'.join(map(str, e.absolute_path)) or '(top)'}: {e.message}"
        for e in sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path))
    ]


def front_matter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    return yaml.safe_load(text[4:end]), text[end + 5 :]


def check_pack(v, root, namespace, name, pack_dir):
    problems = []
    manifest = pack_dir / "pack.yaml"
    rel = manifest.relative_to(root)
    if not manifest.is_file():
        return [f"{MANIFEST}: pack {name!r} has no {rel}"]
    pack = yaml.safe_load(manifest.read_text(encoding="utf-8"))
    problems += schema_errors(v["pack.schema.yaml"], pack, rel)
    if pack.get("id") != name:
        problems.append(f"{rel}: id {pack.get('id')!r} is not its key in {MANIFEST}, {name!r}")
    tools = {}
    for tool in pack.get("tools", []):
        if tool.get("id") in tools:
            problems.append(f"{rel}: tool {tool.get('id')!r} is declared twice")
        tools[tool.get("id")] = tool
    gates = set()
    for gate in pack.get("gates", []):
        gid = gate.get("id")
        if gid in gates:
            problems.append(f"{rel}: gate {gid!r} is declared twice")
        gates.add(gid)
        uses = gate.get("uses", [])
        for used in uses:
            if used not in tools:
                problems.append(f"{rel}: gate {gid!r} uses tool {used!r}, which the pack does not declare")
        run = gate.get("run")
        if isinstance(run, dict):
            roles = [tools[u] for u in uses if u in tools and "choices" in tools[u]]
            if len(roles) != 1:
                problems.append(f"{rel}: gate {gid!r} has a command per choice, so it uses exactly one role")
            elif set(run) != set(roles[0]["choices"]):
                problems.append(
                    f"{rel}: gate {gid!r} has commands for {sorted(run)}, but its role has the choices {sorted(roles[0]['choices'])}"
                )
    params = {p.get("name") for p in pack.get("parameters", [])}
    for line in pack.get("context", []):
        for param in PARAM.findall(line):
            if param not in params:
                problems.append(f"{rel}: context uses undeclared parameter {param!r}")
    for path in sorted((pack_dir / "tenets").glob("*.md")):
        prel = path.relative_to(root)
        meta, body = front_matter(path.read_text(encoding="utf-8"))
        if meta is None:
            problems.append(f"{prel}: no YAML front matter between --- lines")
            continue
        problems += schema_errors(v["tenet.schema.yaml"], meta, prel)
        want = f"{namespace}:{name}/{path.stem}"
        if meta.get("id") != want:
            problems.append(f"{prel}: id {meta.get('id')!r} should be {want!r}")
        gate = (meta.get("check") or {}).get("gate")
        if gate and gate not in gates:
            problems.append(f"{prel}: check names gate {gate!r}, which pack.yaml does not declare")
        for param in PARAM.findall(str(meta.get("statement", ""))):
            if param not in params:
                problems.append(f"{prel}: statement uses undeclared parameter {param!r}")
        sections = set(re.findall(r"^## (.+)$", body, flags=re.M))
        for section in REQUIRED_SECTIONS:
            if section not in sections:
                problems.append(f"{prel}: no '## {section}' section")
    return problems


def main(argv):
    if len(argv) > 2:
        print("usage: validate.py [ROOT]", file=sys.stderr)
        return 2
    root = Path(argv[1]).resolve() if len(argv) == 2 else HERE
    v = load_schemas()
    problems = []
    exported = {}
    manifest_path = root / MANIFEST
    if manifest_path.is_file():
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        errors = schema_errors(v["manifest.schema.yaml"], manifest, MANIFEST)
        problems += errors
        if not errors:
            namespace = manifest["namespace"]
            for name, entry in manifest["packs"].items():
                pack_dir = (root / entry["path"]).resolve()
                if root != pack_dir and root not in pack_dir.parents:
                    problems.append(f"{MANIFEST}: pack {name!r} path {entry['path']!r} is outside the repository")
                    continue
                exported[f"{namespace}:{name}"] = entry
                problems += check_pack(v, root, namespace, name, pack_dir)
    config_path = root / CONFIG
    if config_path.is_file():
        tenets = (yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}).get("tenets")
        if tenets is not None:
            problems += schema_errors(v["settings.schema.yaml"], tenets, f"{CONFIG}: tenets")
            for i, source in enumerate((tenets or {}).get("sources") or []):
                if isinstance(source, dict) and source.get("from") == "self" and source.get("pack") not in exported:
                    problems.append(
                        f"{CONFIG}: tenets/sources/{i}: {source.get('pack')!r} is imported from self, but {MANIFEST} does not export it"
                    )
    if root == HERE:
        for example in sorted((SCHEMAS / "examples").glob("settings*.yaml")):
            data = yaml.safe_load(example.read_text(encoding="utf-8"))
            problems += schema_errors(v["settings.schema.yaml"], data, example.relative_to(HERE))
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
