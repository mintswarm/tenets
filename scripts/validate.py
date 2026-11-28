#!/usr/bin/env python3
"""Validate every pack in the repository against the schemas.

    uv run --with jsonschema==4.23.0 --with pyyaml==6.0.2 scripts/validate.py

Checks each <pack>/pack.yaml against schemas/pack.schema.yaml and each
<pack>/principles/<slug>.md front matter against schemas/principle.schema.yaml,
then what a schema can't say: a principle's id names its pack and file, its
check names a gate of the pack, every {{ parameter }} it uses is declared, and
its body has the Rationale, Compliant and Contradicting sections. The example
settings in schemas/examples/ are checked against schemas/settings.schema.yaml.
Exit 0 when everything holds, 1 with one line per problem otherwise. CI runs it
on every pull request and push to master (.github/workflows/validate.yml).
"""
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
REPO_ID = "@mintswarm/tenets"
PARAM = re.compile(r"\{\{\s*([a-z][a-z0-9_]*)\s*\}\}")
REQUIRED_SECTIONS = ("Rationale", "Compliant", "Contradicting")


def load_schemas():
    schemas = {}
    for path in sorted((ROOT / "schemas").glob("*.schema.yaml")):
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


def main():
    v = load_schemas()
    problems = []
    for manifest in sorted(ROOT.glob("*/pack.yaml")):
        pack_dir = manifest.parent
        rel = manifest.relative_to(ROOT)
        pack = yaml.safe_load(manifest.read_text(encoding="utf-8"))
        problems += schema_errors(v["pack.schema.yaml"], pack, rel)
        if pack.get("id") != pack_dir.name:
            problems.append(f"{rel}: id {pack.get('id')!r} is not the directory name {pack_dir.name!r}")
        gates = {g.get("id") for g in pack.get("gates", [])}
        params = {p.get("name") for p in pack.get("parameters", [])}
        for line in pack.get("context", []):
            for name in PARAM.findall(line):
                if name not in params:
                    problems.append(f"{rel}: context uses undeclared parameter {name!r}")
        for path in sorted((pack_dir / "principles").glob("*.md")):
            prel = path.relative_to(ROOT)
            meta, body = front_matter(path.read_text(encoding="utf-8"))
            if meta is None:
                problems.append(f"{prel}: no YAML front matter between --- lines")
                continue
            problems += schema_errors(v["principle.schema.yaml"], meta, prel)
            want = f"{REPO_ID}:{pack_dir.name}/{path.stem}"
            if meta.get("id") != want:
                problems.append(f"{prel}: id {meta.get('id')!r} should be {want!r}")
            gate = (meta.get("check") or {}).get("gate")
            if gate and gate not in gates:
                problems.append(f"{prel}: check names gate {gate!r}, which pack.yaml does not declare")
            for name in PARAM.findall(str(meta.get("statement", ""))):
                if name not in params:
                    problems.append(f"{prel}: statement uses undeclared parameter {name!r}")
            sections = set(re.findall(r"^## (.+)$", body, flags=re.M))
            for s in REQUIRED_SECTIONS:
                if s not in sections:
                    problems.append(f"{prel}: no '## {s}' section")
    for example in sorted((ROOT / "schemas" / "examples").glob("settings*.yaml")):
        data = yaml.safe_load(example.read_text(encoding="utf-8"))
        problems += schema_errors(v["settings.schema.yaml"], data, example.relative_to(ROOT))
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
