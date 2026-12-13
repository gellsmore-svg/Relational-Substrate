#!/usr/bin/env python3
"""Reproduce the unapproved, test-copy-only CBO four-overlay input.

Assemble the frozen 576 replay first. This script checks its exact bytes and
all four deltas, then prints only the reviewed 578-operation input. It never
opens a model service, writes model state, or approves anything.
"""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import runpy
import sys

BASE = "f0d3de7cf53b1f0a3572f4eb2d2d58ce0d85c43d388a30c0878b13dca7f6bb04"
OUTPUT = "ab25f518206d6b9c1ea1962135a65087c0c8377a4ea5428bf63b77bbf46f2010"
DELTAS = (
    ("cbo-578-epistemic-boundary-optional-amendment.json",
     "d7e9cb88a3e1007bf5f38483bc7d4e182c021dd0d3228a1b528e78a41e4e6085"),
    ("cbo-ch12-embodiment-optional-source-amendment.json",
     "e8b2af351a01c73e22fde961334a310ddebd1c2ea1f588a4ba248b5ef989f4de"),
    ("cbo-ch13-revelation-optional-source-amendment.json",
     "7a5f64be469d6cc9ec8261fc2adfae9825c5f223bfad063eb051d19c4c3ccb6a"),
    ("cbo-ch15-restoration-optional-source-amendment.json",
     "56251a293715522bd21720373f1c5fed8cdd5a4d7ae951297a0d84e76d2f1cfb"),
)


def assemble(baseline: Path) -> bytes:
    original = baseline.read_bytes()
    if sha256(original).hexdigest() != BASE:
        raise ValueError("Expected the exact frozen 576 replay")
    directory = Path(__file__).resolve().parent
    helper = runpy.run_path(str(directory / "assemble-cbo-current-review.py"))
    proposal = json.loads(original)
    ops = proposal["changes"]
    records = helper["index"](ops, "add_record", "record", "id")
    seen = set()
    for name, digest in DELTAS:
        raw = (directory / name).read_bytes()
        if sha256(raw).hexdigest() != digest:
            raise ValueError(f"Changed delta: {name}")
        delta = json.loads(raw)
        if delta["input_sha256"] != BASE:
            raise ValueError(f"Unexpected input for {name}")
        replacements = delta["record_field_replacements"]
        if seen & replacements.keys():
            raise ValueError(f"Overlapping replacements in {name}")
        seen.update(replacements)
        helper["replace_fields"](records, replacements)
        ops.extend(delta["changes"])
    if len(ops) != 578:
        raise ValueError(f"Expected 578 operations, found {len(ops)}")
    proposal["title"] = "CBO unapproved all four optional overlays"
    rendered = helper["render"](proposal).encode("utf-8")
    if sha256(rendered).hexdigest() != OUTPUT:
        raise ValueError("Replayed bytes differ from the tested artifact")
    return rendered


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    args = parser.parse_args()
    try:
        output = assemble(args.baseline)
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(2, f"{exc}\n")
    sys.stdout.buffer.write(output)
