"""Validate the CBO 2.9.2 living candidate view on one disposable model.

The 2.9.1 view, built exactly as ``rehearse_cbo291_living_view.py`` builds it, followed by the 2.9.2
corrections (``cbo292-corrective-candidate-input.json``). The account of the 2.9.1 part follows.

The 2.9 reconciled view (504 operations, built exactly as ``rehearse_cbo29_living_view.py`` builds
it, amendments included) followed by the 2.9.1 author-directed refinement
(``cbo291-author-refinement-candidate-input.json``, 50 operations: record revisions as
``update_record`` patches on existing identities, new distinctions as new records).

Same discipline as 2.9: the live RS model cannot validate (``projection.missing``, SCL #103), so
the only approval anywhere is the disclosed disposable projection-repair fixture on a throw-away
scratch checkout. The semantic proposal is proposed and previewed, never approved or committed.
Run: ``python3 -I rehearse_cbo292_living_view.py --scl-ref <sha> [--out receipt.json]`` with SCL's
``src/tooling`` on PYTHONPATH.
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
_spec = importlib.util.spec_from_file_location("cbo29", HERE / "rehearse_cbo29_living_view.py")
cbo29 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cbo29)

REFINEMENT_INPUT = HERE / "cbo291-author-refinement-candidate-input.json"
REFINEMENT_SOURCE = ("meta/iomr-inputs/rs/author-ontological-refinement-2026-12-19.md",
                     "78245854dd0a69f8c801b990eddf71e9267e6fa1")

CORRECTIVE_INPUT = HERE / "cbo292-corrective-candidate-input.json"
CORRECTIVE_SOURCE = ("books/v2/analysis/v2.9.1-comprehensive-review-findings.md",
                     "450ca0652124b4f2a4d8f2836a3a0269664c766a")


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
        refinement = json.loads(REFINEMENT_INPUT.read_text())["changes"]
        corrective = json.loads(CORRECTIVE_INPUT.read_text())["changes"]
        seen = set(cbo29.identities(m27))
        for label, part in (("#30 boundary", boundary), ("#31 intent", intent), ("2.9.1 refinement", refinement),
                            ("2.9.2 corrections", corrective)):
            clash = seen.intersection(cbo29.identities(part))
            if clash:
                raise ValueError(f"{label} overlay re-declares existing identities: {sorted(clash)}")
            seen.update(cbo29.identities(part))
        updated = [c["id"] for c in refinement + corrective if c["op"] == "update_record"]
        missing = [rid for rid in updated if rid not in seen]
        if missing:
            raise ValueError(f"the overlays revise records absent from the 2.9 view: {missing}")
        changes = m27 + boundary + intent + refinement + corrective
        before, candidate = scratch / "before", scratch / "candidate"
        for directory in (before, candidate):
            git(root, "worktree", "add", "--detach", str(directory), cbo29.REVIEW_BASE)
        try:
            for path, ref in (cbo29.TRUTH_SOURCE, cbo29.BOUNDARY_SOURCE, cbo29.INTENT_SOURCE, REFINEMENT_SOURCE,
                              CORRECTIVE_SOURCE):
                (candidate / path).parent.mkdir(parents=True, exist_ok=True)
                (candidate / path).write_text(git(root, "show", f"{ref}:{path}"))
            svc = ModelService(candidate, approval=ReviewerApproval())
            revision = svc.execute("get_model_revision")["model_revision"]
            plan = svc.execute("plan_metamodel_migration")["data"]["projection_patch"]
            assert not plan["findings"], plan
            p = svc.execute("propose_change", title="Disposable projection test fixture", changes=[plan["change"]],
                            expected_revision=revision, origin="ai-inferred", author="CBO 2.9.2 scratch test")
            proposal = p["data"]["proposal_id"]
            approval = svc.execute("approve_change", proposal_id=proposal,
                                   identity="disposable CBO 2.9.2 scratch fixture (not a human approval)",
                                   expected_revision=revision)
            assert approval["status"] == "ok", approval
            result = svc.execute("commit_change", proposal_id=proposal, expected_revision=revision)
            assert result["status"] == "ok", result
            replay = verify_transition(before, candidate, ReviewerApproval())
            assert not replay, replay
            repaired = svc.execute("get_model_revision")["model_revision"]
            p = svc.execute("propose_change",
                            title="CBO 2.9.2 living view: 2.9.1 view + corrections after the whole-book review",
                            changes=changes, expected_revision=repaired,
                            origin="ai-inferred", author="CBO 2.9.2 scratch test")
            if p["status"] != "ok":
                print(json.dumps(p, indent=2, default=str)[:6000])
                raise SystemExit("proposal refused")
            preview = svc.execute("preview_change", proposal_id=p["data"]["proposal_id"], limit=1)
            v = preview["data"]
            receipt = {
                "service": args.scl_ref,
                "review_base": cbo29.REVIEW_BASE,
                "overlays": {
                    "m27_m28_combined": {"script_commit": cbo29.M27_SCRIPT, "operations": len(m27)},
                    "epistemic_boundary_rs30": {"branch_head": boundary_head, "operations": len(boundary)},
                    "divine_intent_rs31": {"commit": cbo29.INTENT_COMMIT, "operations": len(intent)},
                    "author_refinement_cbo291": {"input": REFINEMENT_INPUT.name, "source_ref": REFINEMENT_SOURCE[1],
                                                 "operations": len(refinement),
                                                 "record_revisions": [c["id"] for c in refinement if c["op"] == "update_record"]},
                    "corrections_cbo292": {"input": CORRECTIVE_INPUT.name, "source_ref": CORRECTIVE_SOURCE[1],
                                           "operations": len(corrective),
                                           "record_revisions": [c["id"] for c in corrective if c["op"] == "update_record"]},
                },
                "operation_count": len(changes),
                "identity_conflicts": [],
                "amendments": "cbo29-living-view-amendments.json (2.9, unchanged)",
                "refused_legacy_views": plan["unresolvable_pins"],
                "repaired_scratch_revision": repaired,
                "trusted_scratch_replay": "valid",
                "proposal_revision": v.get("proposal_revision"),
                "candidate_revision": (v.get("approval_payload") or {}).get("candidate_revision"),
                "validation": v.get("validation_status"),
                "findings": v.get("validation_findings"),
                "approval_verified_for_candidate": v.get("approval_verified"),
                "semantic_approval_recorded": False,
            }
            text = json.dumps(receipt, indent=2, default=str)
            print(text)
            if args.out:
                Path(args.out).write_text(text + "\n")
            assert v.get("validation_status") == "valid", v.get("validation_findings")
        finally:
            for directory in (before, candidate):
                git(root, "worktree", "remove", "--force", str(directory))


if __name__ == "__main__":
    main()
