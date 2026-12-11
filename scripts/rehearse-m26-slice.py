"""Rehearse the reviewed slice without accepting a migration or an author decision."""

import argparse
import hashlib
import json
import subprocess
from copy import deepcopy
from pathlib import Path

from scl.service import ModelService

BASE = "97fe478627903a1e77ff773db97d14da41f93cf6"
AUDIT = "a14a9705f294c4bb5177e284e55e6abbd2d9377f"
REVIEW = "54621ad7a70272f94e14ab16a190bfa26b15ce01"
PREFIX = "meta/iomr-inputs/rs/"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verified_input(root):
    original = git(root, "show", f"{BASE}:{PREFIX}slice-01-assembled-review-input.json")
    source = json.loads(original)
    overlay = json.loads(git(root, "show", f"{AUDIT}:{PREFIX}slice-01-independent-audit-response.json"))
    blob = git(root, "rev-parse", f"{BASE}:{PREFIX}slice-01-assembled-review-input.json").decode().strip()
    if blob != overlay["base_input_blob"] or len(source["changes"]) != 443:
        raise ValueError("The review overlay refers to a different assembled input.")
    changes = deepcopy(source["changes"])
    records = {op["record"]["id"]: op["record"] for op in changes if op["op"] == "add_record"}
    for record_id, applicability in overlay["epistemic_applicability_replacements"].items():
        records[record_id]["metadata"]["epistemic"]["applicability"] = applicability
    vorton = records["proposition-cbo-e-059"]["metadata"]["epistemic"]
    vorton["adoption"] = "undetermined"
    vorton["applicability"] = "Historical first-edition mechanism family. CBO 2.8.2 does not rely on this mechanism."
    vorton["warrants"][0]["rationale"] = (
        "Keep the historical mechanism separate from model-scoped learning about invariant organisation and "
        "from an empirical reopening condition. The recovered record does not settle the original July test."
    )
    changes.extend(overlay["changes"])
    changes.append({"op": "add_question", "question": {
        "Question": "How should post-Fall animal mortality and conventional fossil chronology be represented as unresolved rivals?",
        "Context": "RS-D01 in the independent review. Keep the author's position and the chronology as explicitly attributed alternatives.",
        "Raised by": "M2.6 Codex author-review candidate",
        "Date raised": "2026-12-10",
        "Status": "open",
        "Risk Level": "Medium",
        "Owner": "Book author",
        "Blocks": "proposition-cbo-e-098",
        "Resolution": "unresolved",
        "Evidence": "cbo-main-e:meta/iomr-inputs/rs/appendix-e-main-source.md#L475",
    }})
    return original, changes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("scratch", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = args.scratch.resolve()
    if git(root, "rev-parse", "HEAD").decode().strip() != BASE or git(root, "branch", "--show-current").strip():
        raise ValueError("Use a disposable detached worktree at the precise review basis.")
    schema = root / json.loads((root / "imk.json").read_text())["model"] / "metamodel.json"
    before = file_digest(schema)
    original, changes = verified_input(root)
    service = ModelService(root)
    revision = service.execute("get_model_revision")["model_revision"]
    plan = service.execute("plan_metamodel_migration")
    review = service.execute("review_projection_rebaseline")
    if review["status"] != "ok":
        raise RuntimeError(review)
    check = service.execute("review_projection_rebaseline", packet=review["data"])
    primary = service.execute(
        "propose_change", title="M2.6 scratch candidate for author review", changes=changes,
        expected_revision=revision, origin="ai-inferred", author="Codex",
    )
    preview = None
    if primary["status"] == "ok":
        response = service.execute("preview_change", proposal_id=primary["data"]["proposal_id"], limit=1)
        data = response.get("data") or {}
        preview = {key: data.get(key) for key in (
            "state", "validation_status", "validation_findings", "approval_verified", "proposal_revision",
        )}
    if before != file_digest(schema) or revision != service.execute("get_model_revision")["model_revision"]:
        raise RuntimeError("Canonical state changed during a read-only migration rehearsal.")
    output = {
        "scratch_git_basis": BASE, "review_pr_head": REVIEW, "audit_commit": AUDIT,
        "assembled_sha256": hashlib.sha256(original).hexdigest(), "current_model_revision": revision,
        "number_of_candidate_operations": len(changes), "governed_plan": plan["data"]["projection_patch"],
        "rebaseline": review["data"], "review_packet_check": check["data"],
        "candidate_status": primary["status"], "candidate_findings": primary.get("findings"),
        "proposal_revision": (primary.get("data") or {}).get("proposal_revision"),
        "preview": preview,
        "canonical_unchanged": True,
    }
    args.output.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
