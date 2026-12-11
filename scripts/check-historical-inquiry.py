"""Verify the historical evidence or emit one precommitted evaluation input."""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "meta/iomr-inputs/rs"


def verify_sources(sources: list[dict], abigail_root: Path) -> set[str]:
    repos = {"Relational-Substrate": ROOT, "Abigail": abigail_root}
    verified = set()
    for source in sources:
        identity = source["id"]
        if identity in verified:
            raise SystemExit(f"Duplicate source identity {identity}")
        repo = repos[source["repository"]]
        target = f"{source['commit']}:{source['path']}"
        try:
            raw = subprocess.check_output(["git", "-C", repo, "show", target], stderr=subprocess.DEVNULL)
        except subprocess.CalledProcessError:
            raise SystemExit(f"Missing pinned source {identity} at {target}") from None
        if hashlib.sha256(raw).hexdigest() != source["sha256"]:
            raise SystemExit(f"Pinned bytes differ for {identity}")
        if source["anchor"] not in raw.decode().splitlines():
            raise SystemExit(f"Anchor absent in {identity}")
        verified.add(identity)
    return verified


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--abigail-root", type=Path, required=True)
    parser.add_argument("--case")
    args = parser.parse_args()
    sources = json.loads((FIXTURES / "historical-inquiry-sources.json").read_text())
    verified = verify_sources(sources, args.abigail_root)
    cases = {}
    for case in json.loads((FIXTURES / "historical-inquiry-cases.json").read_text()):
        identity = case["id"]
        if identity in cases or not case["sources"] or set(case["sources"]) - verified:
            raise SystemExit(f"Duplicate case or unknown evidence for {identity}")
        cases[identity] = case["input"]
    if args.case is None:
        print(f"Verified {len(verified)} pinned sources and {len(cases)} evaluation cases")
    elif args.case in cases:
        print(cases[args.case])
    else:
        parser.error("Unknown case")


if __name__ == "__main__":
    main()
