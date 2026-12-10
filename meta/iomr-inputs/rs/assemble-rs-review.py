"""Assemble the 10 December RS review snapshot; stdout only, no apply or approval.

Run from a checkout containing the pinned inputs:
  PYTHONPATH=/path/to/reviewed/SCL/src/tooling python meta/iomr-inputs/rs/assemble-rs-review.py > /tmp/rs-review.json

Use SCL b771e31fc4d9da619f1bdb3c08bb36d9865165be for this rehearsal.
The output is a proposal input, not a migration or a validation result.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

INPUTS = {
    "slice-01-e10-assembled-review-input.json": "9a67321a1203f93e96df2c232f62966d338e5c02",
    "slice-01-absence-calibration-amendment.json": "8104ac315aae4c28f86bcc766eab8fdd340ee699",
    "personhood-fall-restoration-candidate-amendment.json": "8255a10bd68018a7ce31e17fec0ab29fad50d633",
    "cbo-ch12-15-coverage-amendment.json": "a0b0e6eb8abdb3c6a89bec7d698228bfaff0df14",
}

def load(root, name):
    data = (root / "meta" / "iomr-inputs" / "rs" / name).read_bytes()
    oid = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if oid != INPUTS[name]:
        raise ValueError(f"Input drift at {name}: expected {INPUTS[name]}, found {oid}")
    return json.loads(data)

def assemble(root):
    from scl.service import ModelService
    from scl.foundations import foundation_violation
    base_name, *overlays = INPUTS
    changes = load(root, base_name)["changes"]
    records = {op["record"]["id"]: op["record"] for op in changes if op["op"] == "add_record"}
    for name in overlays:
        overlay = load(root, name)
        for key, replacements in overlay["record_field_replacements"].items():
            for field, value in replacements.items():
                node = records[key]
                *parents, leaf = field.split(".")
                for part in parents:
                    node = node[part]
                if leaf not in node:
                    raise ValueError(f"Unexpected replacement of absent field: {key}.{field}")
                node[leaf] = value
        for op in overlay["changes"]:
            if op["op"] == "add_record":
                record = op["record"]
                if record["id"] in records:
                    raise ValueError(f"Duplicate addition: {record['id']}")
                records[record["id"]] = record
            changes.append(op)

    for op_name, key, id_key in (("add_record", "record", "id"),
                                  ("add_relationship", "relationship", "id"),
                                  ("declare_source", "source", "alias"),
                                  ("add_question", "question", "Question")):
        identifiers = [op[key][id_key] for op in changes if op["op"] == op_name]
        if len(set(identifiers)) != len(identifiers):
            raise ValueError(f"Duplicate {op_name} IDs")
    if len(changes) != 486:
        raise ValueError(f"Expected 486 operations, found {len(changes)}")

    # Classify scope only. This reads the model; it does not write a proposal,
    # alter a pin, migrate a schema or grant an approval.
    snapshot = ModelService(root).storage.load()
    nodes = dict(snapshot.by_id)
    links = {link["id"]: link for link in snapshot.relationships}
    for op in changes:
        if foundation_violation(snapshot, op, nodes, links):
            op["foundation_change"] = True
        if op["op"] == "add_record":
            nodes[op["record"]["id"]] = op["record"]
        if op["op"] == "add_relationship":
            links[op["relationship"]["id"]] = op["relationship"]
    return {"title": "CBO and RS model review: 10 December snapshot", "changes": changes}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="RS repository root")
    args = parser.parse_args()
    try:
        text = json.dumps(assemble(args.root.resolve()), ensure_ascii=False, indent=2) + "\n"
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    sys.stdout.buffer.write(text.encode())
