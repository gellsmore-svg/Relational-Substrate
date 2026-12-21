"""Validate the CBO 2.9.5 living model view on a disposable model.

This extends the 2.9.4 view with ``cbo295-darkness-ontology-input.json``. The live RS model
still has the documented semantic-projection barrier, so the service-planned repair is applied only
to a throw-away worktree. The semantic amendment is previewed and validated, never committed to the
canonical model by this script.
"""

import argparse
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from scl.approval import ReviewerApproval
from scl.governance import verify_transition
from scl.service import ModelService

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cbo294", HERE / "rehearse_cbo294_living_view.py")
cbo294 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cbo294)
cbo292 = cbo294.cbo292
cbo29 = cbo294.cbo29

DARKNESS_INPUT = HERE / "cbo295-darkness-ontology-input.json"
DARKNESS_SOURCE = (
    "meta/iomr-inputs/rs/author-darkness-ontology-and-opening-2026-12-21.md",
    "b4fc83b803d1c189698532f7f667974409a6c93b",
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scl-ref", required=True)
    parser.add_argument("--out")
    args = parser.parse_args()
    root = HERE.parents[2]
    git = cbo29.git
    boundary_head = git(root, "rev-parse", cbo29.BOUNDARY_BRANCH).strip()

    with TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        m27 = cbo29.load_m27(root, scratch)
        boundary = json.loads(git(root, "show", f"{boundary_head}:{cbo29.BOUNDARY_INPUT}"))["changes"]
        intent = json.loads(git(root, "show", f"{cbo29.INTENT_COMMIT}:{cbo29.INTENT_INPUT}"))["changes"]
        amendments = json.loads((HERE / "cbo29-living-view-amendments.json").read_text())
        boundary, intent = cbo29.apply_amendments(amendments, {"rs30": boundary, "rs31": intent})
        refinement = json.loads(cbo292.REFINEMENT_INPUT.read_text())["changes"]
        corrective = json.loads(cbo292.CORRECTIVE_INPUT.read_text())["changes"]
        authority = json.loads(cbo294.AUTHORITY_INPUT.read_text())["changes"]
        darkness = json.loads(DARKNESS_INPUT.read_text())["changes"]

        seen = set(cbo29.identities(m27))
        for label, part in (
            ("#30 boundary", boundary),
            ("#31 intent", intent),
            ("2.9.1 refinement", refinement),
            ("2.9.2 corrections", corrective),
            ("2.9.4 authority", authority),
            ("2.9.5 darkness", darkness),
        ):
            clash = seen.intersection(cbo29.identities(part))
            if clash:
                raise ValueError(f"{label} overlay re-declares existing identities: {sorted(clash)}")
            seen.update(cbo29.identities(part))

        overlays = refinement + corrective + authority + darkness
        updated = [c["id"] for c in overlays if c["op"] == "update_record"]
        missing = [record_id for record_id in updated if record_id not in seen]
        if missing:
            raise ValueError(f"overlays revise records absent from the living view: {missing}")
        changes = m27 + boundary + intent + overlays

        before, candidate = scratch / "before", scratch / "candidate"
        for directory in (before, candidate):
            git(root, "worktree", "add", "--detach", str(directory), cbo29.REVIEW_BASE)
        try:
            sources = (
                cbo29.TRUTH_SOURCE,
                cbo29.BOUNDARY_SOURCE,
                cbo29.INTENT_SOURCE,
                cbo292.REFINEMENT_SOURCE,
                cbo292.CORRECTIVE_SOURCE,
                cbo294.AUTHORITY_SOURCE,
                DARKNESS_SOURCE,
            )
            for path, ref in sources:
                (candidate / path).parent.mkdir(parents=True, exist_ok=True)
                (candidate / path).write_text(git(root, "show", f"{ref}:{path}"))

            service = ModelService(candidate, approval=ReviewerApproval())
            revision = service.execute("get_model_revision")["model_revision"]
            plan = service.execute("plan_metamodel_migration")["data"]["projection_patch"]
            assert not plan["findings"], plan
            repair = service.execute(
                "propose_change",
                title="Disposable projection test fixture",
                changes=[plan["change"]],
                expected_revision=revision,
                origin="ai-inferred",
                author="CBO 2.9.5 scratch test",
            )
            repair_id = repair["data"]["proposal_id"]
            checked = service.execute(
                "approve_change",
                proposal_id=repair_id,
                identity="disposable CBO 2.9.5 scratch fixture",
                expected_revision=revision,
            )
            assert checked["status"] == "ok", checked
            committed = service.execute("commit_change", proposal_id=repair_id, expected_revision=revision)
            assert committed["status"] == "ok", committed
            assert not verify_transition(before, candidate, ReviewerApproval())

            repaired = service.execute("get_model_revision")["model_revision"]
            proposal = service.execute(
                "propose_change",
                title="CBO 2.9.5 living view: darkness ontology and communication order",
                changes=changes,
                expected_revision=repaired,
                origin="ai-inferred",
                author="CBO 2.9.5 synthesis from author direction of 21 December 2026",
            )
            if proposal["status"] != "ok":
                print(json.dumps(proposal, indent=2, default=str)[:6000])
                raise SystemExit("proposal refused")
            preview = service.execute("preview_change", proposal_id=proposal["data"]["proposal_id"], limit=1)["data"]
            receipt = {
                "service": args.scl_ref,
                "review_base": cbo29.REVIEW_BASE,
                "operation_count": len(changes),
                "darkness_correction": {
                    "input": DARKNESS_INPUT.name,
                    "source_ref": DARKNESS_SOURCE[1],
                    "operations": len(darkness),
                    "record_revisions": [c["id"] for c in darkness if c["op"] == "update_record"],
                },
                "identity_conflicts": [],
                "repaired_scratch_revision": repaired,
                "trusted_scratch_replay": "valid",
                "proposal_revision": preview.get("proposal_revision"),
                "candidate_revision": (preview.get("approval_payload") or {}).get("candidate_revision"),
                "validation": preview.get("validation_status"),
                "findings": preview.get("validation_findings"),
                "semantic_transition_committed": False,
                "author_direction": "darkness is ontologically real; corpus familiarity supplies no ontological privilege",
            }
            output = json.dumps(receipt, indent=2, default=str)
            print(output)
            if args.out:
                Path(args.out).write_text(output + "\n")
            assert preview.get("validation_status") == "valid", preview.get("validation_findings")
        finally:
            for directory in (before, candidate):
                git(root, "worktree", "remove", "--force", str(directory))


if __name__ == "__main__":
    main()
