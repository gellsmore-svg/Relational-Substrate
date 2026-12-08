"""Read-only review of the three RS candidates and an isolated lossless preview."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

SCL = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(SCL / "src/tooling"))
from scl.service import ModelService  # noqa: E402

APPENDIX = Path("books/v2/manuscript/21-appendix-e-ontology.md")
BRANCHES = {
    "main": "origin/main",
    "#20": "origin/iomr/consumer-root",
    "#23": "origin/book/cbo-iomr-first-pass",
    "#24": "origin/review/p3-metamodel-proving-ground",
}


def checkout(ref, destination):
    archive = subprocess.check_output(["git", "archive", ref])
    subprocess.run(["tar", "-x", "-C", str(destination)], input=archive, check=True)


def review(root):
    service = ModelService(root)
    validation = service.execute("validate_model")
    plan = service.execute("plan_metamodel_migration")
    if plan["status"] != "ok":
        return validation, plan, None

    # Repair projection in the disposable rehearsal only. The checked-in
    # customised metamodel needs a separately reviewed trust-root change.
    model = root / "meta/iomr-model"
    schema_path = model / "metamodel.json"
    schema = json.loads(schema_path.read_text())
    shipped = SCL / "src/tooling/scl/metamodels/iomr-evolved-2.1.0.json"
    if not schema.get("semantic_projection"):
        schema["semantic_projection"] = json.loads(shipped.read_text())["semantic_projection"]
        schema_path.write_text(json.dumps(schema) + "\n")
    rehearsal = ModelService(root)
    records = json.loads((model / "nodes/records.json").read_text())
    descriptions = {record["id"]: record["description"] for record in records}
    changes = plan["data"]["alias_migration"]["changes"]
    response = rehearsal.execute(
        "propose_change", title="Isolated proof of redundant alias removal",
        changes=changes, expected_revision=rehearsal.execute("get_model_revision")["model_revision"],
        author="Codex",
    )
    candidate = response["data"]
    if response["status"] != "ok":
        raise ValueError(response["findings"])
    if candidate["validation_status"] != "valid" or candidate["approval_verified"]:
        raise ValueError(candidate["validation_findings"])
    for record in candidate["records"]["items"]:
        assert record["description"] == descriptions[record["id"]]
        assert "statement" not in record["metadata"]
    return validation, plan, {
        "changes": len(changes),
        "exact_proposal_revision": candidate["proposal_revision"],
        "validation": candidate["validation_status"],
        "approval_verified": candidate["approval_verified"],
    }


def main():
    output = {}
    with TemporaryDirectory(prefix="rs-migration-") as area:
        for name, ref in BRANCHES.items():
            root = Path(area) / name
            root.mkdir()
            checkout(ref, root)
            ids = [
                {"id": path.stem, "state": json.loads(path.read_text())["state"]}
                for path in sorted((root / ".scl/proposals").glob("*.json"))
                if json.loads(path.read_text())["state"] in {"proposed", "approved"}
            ]
            row = {
                "head": subprocess.check_output(["git", "rev-parse", ref], text=True).strip(),
                "appendix_e_sha256": hashlib.sha256((root / APPENDIX).read_bytes()).hexdigest()
                if (root / APPENDIX).is_file() else None,
                "open_proposals": ids,
            }
            if name == "#24":
                validation, plan, rehearsal = review(root)
                row.update(base_revision=validation["model_revision"], validation=validation["findings"],
                           migration_steps=plan.get("data", {}).get("steps"), isolated_preview=rehearsal)
            output[name] = row
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
