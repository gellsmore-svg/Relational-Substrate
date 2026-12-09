"""Check the pinned source, or print only the model input for one synthetic case."""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path


root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--case")
args = parser.parse_args()
fixture = json.loads((root / "meta/iomr-inputs/rs/epistemic-fixture.json").read_text())
source = fixture["source"]
original = subprocess.check_output(["git", "-C", root, "show", f"{source['commit']}:{source['path']}"])
if hashlib.sha256(original).hexdigest() != source["sha256"]:
    raise SystemExit("Pinned manuscript bytes do not match.")
lines = original.decode().splitlines()
for anchor in ("absence_lines", "proof_lines"):
    start, end = source[anchor]
    if not (1 <= start <= end <= len(lines)):
        raise SystemExit(f"Locators outside pinned source: {anchor}")
cases = {entry["id"]: entry["input"] for entry in fixture["cases"]}
if len(cases) != len(fixture["cases"]):
    raise SystemExit("Duplicate case identity.")
if args.case:
    if args.case not in cases:
        parser.error("Unknown case")
    print(cases[args.case])
else:
    print(f"Verified {len(cases)} fixture cases against {source['commit']}")
