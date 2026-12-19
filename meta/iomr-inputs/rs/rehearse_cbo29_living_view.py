"""Validate the reconciled living candidate view for CBO revision 2.9 on one disposable model.

Combines, in order and without rewriting any of them:

1. the 453-operation M2.7/M2.8 combined input (Slice 1 + RS #25 historical overlay
   + RS #27/#28 truth/reality overlay), rebuilt exactly as ``rehearse_m27_combined.py`` does;
2. the RS #30 epistemic-boundary candidate (12 Dec 2026, unmerged branch head);
3. the RS #31 divine ontological intent extension (19 Dec 2026, merged to main).

The base is the canonical RS model at REVIEW_BASE (unchanged on main through 19232ed).
Live RS cannot validate any proposal (``projection.missing``, SCL #103), so — exactly as in
M2.7 — the only approval recorded anywhere is the disclosed, disposable projection-repair
fixture on a throw-away scratch checkout. The semantic proposal is proposed and previewed,
never approved or committed. Nothing here is an authenticated approval or adoption.
"""

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from scl.approval import ReviewerApproval
from scl.governance import verify_transition
from scl.service import ModelService

REVIEW_BASE = "97fe478627903a1e77ff773db97d14da41f93cf6"
M27_SCRIPT = "3bc70fe688015cd3dfc59dfd01a1dedaf28da625"  # main merge of #28 holding rehearse_m27_combined.py
BOUNDARY_BRANCH = "origin/review/epistemic-boundary-2026-12-12"
BOUNDARY_INPUT = "meta/iomr-inputs/rs/epistemic-boundary-candidate-input.json"
BOUNDARY_SOURCE = ("meta/iomr-inputs/rs/author-epistemic-boundary-direction-2026-12-12.md",
                   "444a0c761e4cc0a6f3f1676c550a4a72a59ca776")
INTENT_COMMIT = "19232ed63d6980ffbe6630ddd5db2b4831d59ca0"
INTENT_INPUT = "meta/iomr-inputs/rs/divine-ontological-intent-candidate-input.json"
INTENT_SOURCE = ("meta/iomr-inputs/rs/author-divine-ontological-intent-2026-12-19.md",
                 "a414232c3fd7bb48a12a76785b84a278aec27049")
TRUTH_SOURCE = ("meta/iomr-inputs/rs/author-truth-reality-clarification-2026-12-10.md",
                "71752a3408284ad556e8efeb18020ab0dcdac978")


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True)


def identities(changes):
    out = []
    for c in changes:
        for key in ("record", "relationship"):
            if key in c and "id" in c[key]:
                out.append(c[key]["id"])
    return out


def apply_amendments(amendments, overlays):
    """Apply the recorded reconciliation amendments; each must match exactly once."""
    for a in amendments["amendments"]:
        if a["kind"] == "question_field":
            hits = [c for c in overlays["rs31"] if c["op"] == a["match"]["op"]
                    and c["question"]["Question"] == a["match"]["Question"]]
            assert len(hits) == 1 and hits[0]["question"][a["field"]] == a["before"], a
            hits[0]["question"][a["field"]] = a["after"]
        elif a["kind"] == "citation_text":
            text = json.dumps(overlays[a["overlay"]], ensure_ascii=False)
            assert a["before"] in text, a
            overlays[a["overlay"]] = json.loads(text.replace(a["before"], a["after"]))
        elif a["kind"] == "add_change":
            overlays[a["overlay"]].append(a["change"])
        else:
            raise ValueError(a["kind"])
    return overlays["rs30"], overlays["rs31"]


def load_m27(root, scratch):
    module_file = scratch / "m27_combined.py"
    module_file.write_text(git(root, "show", f"{M27_SCRIPT}:meta/iomr-inputs/rs/rehearse_m27_combined.py"))
    spec = importlib.util.spec_from_file_location("m27_combined", module_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    changes = module.combined(root, scratch)
    assert len(changes) == 453
    return changes


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scl-ref", required=True)
    parser.add_argument("--out")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]
    boundary_head = git(root, "rev-parse", BOUNDARY_BRANCH).strip()
    with TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        m27 = load_m27(root, scratch)
        boundary = json.loads(git(root, "show", f"{boundary_head}:{BOUNDARY_INPUT}"))["changes"]
        intent = json.loads(git(root, "show", f"{INTENT_COMMIT}:{INTENT_INPUT}"))["changes"]
        amendments = json.loads((Path(__file__).parent / "cbo29-living-view-amendments.json").read_text())
        boundary, intent = apply_amendments(amendments, {"rs30": boundary, "rs31": intent})
        seen = set(identities(m27))
        for label, part in (("#30 boundary", boundary), ("#31 intent", intent)):
            clash = seen.intersection(identities(part))
            if clash:
                raise ValueError(f"{label} overlay re-declares existing identities: {sorted(clash)}")
            seen.update(identities(part))
        changes = m27 + boundary + intent
        before, candidate = scratch / "before", scratch / "candidate"
        for directory in (before, candidate):
            git(root, "worktree", "add", "--detach", str(directory), REVIEW_BASE)
        try:
            for path, ref in (TRUTH_SOURCE, BOUNDARY_SOURCE, INTENT_SOURCE):
                (candidate / path).write_text(git(root, "show", f"{ref}:{path}"))
            svc = ModelService(candidate, approval=ReviewerApproval())
            revision = svc.execute("get_model_revision")["model_revision"]
            plan = svc.execute("plan_metamodel_migration")["data"]["projection_patch"]
            assert not plan["findings"], plan
            p = svc.execute("propose_change", title="Disposable projection test fixture", changes=[plan["change"]],
                            expected_revision=revision, origin="ai-inferred", author="CBO 2.9 scratch test")
            proposal = p["data"]["proposal_id"]
            approval = svc.execute("approve_change", proposal_id=proposal,
                                   identity="disposable CBO 2.9 scratch fixture (not a human approval)",
                                   expected_revision=revision)
            assert approval["status"] == "ok", approval
            result = svc.execute("commit_change", proposal_id=proposal, expected_revision=revision)
            assert result["status"] == "ok", result
            replay = verify_transition(before, candidate, ReviewerApproval())
            assert not replay, replay
            repaired = svc.execute("get_model_revision")["model_revision"]
            p = svc.execute("propose_change",
                            title="CBO 2.9 living view: M2.7/M2.8 + epistemic boundary + divine ontological intent",
                            changes=changes, expected_revision=repaired,
                            origin="ai-inferred", author="CBO 2.9 scratch test")
            assert p["status"] == "ok", p.get("findings")
            preview = svc.execute("preview_change", proposal_id=p["data"]["proposal_id"], limit=1)
            assert preview["status"] == "ok", preview.get("findings")
            v = preview["data"]
            try:
                coverage = svc.execute("get_coverage").get("data")
            except Exception as exc:  # operation name differs between SCL revisions
                coverage = f"unavailable: {exc}"
            receipt = {
                "service": args.scl_ref,
                "review_base": REVIEW_BASE,
                "overlays": {
                    "m27_m28_combined": {"script_commit": M27_SCRIPT, "operations": len(m27)},
                    "epistemic_boundary_rs30": {"branch_head": boundary_head, "operations": len(boundary)},
                    "divine_intent_rs31": {"commit": INTENT_COMMIT, "operations": len(intent)},
                },
                "operation_count": len(changes),
                "identity_conflicts": [],
                "amendments": "cbo29-living-view-amendments.json",
                "unamended_findings": "1 questions.fields, then 8 ref.evidence + 9 epistemic.attribution + 1 trace.reach-intent; see amendments file",
                "refused_legacy_views": plan["unresolvable_pins"],
                "repaired_scratch_revision": repaired,
                "trusted_scratch_replay": "valid",
                "proposal_revision": v["proposal_revision"],
                "candidate_revision": (v.get("approval_payload") or {}).get("candidate_revision"),
                "validation": v["validation_status"],
                "findings": v["validation_findings"],
                "approval_verified_for_candidate": v["approval_verified"],
                "semantic_approval_recorded": False,
                "coverage": coverage,
            }
            text = json.dumps(receipt, indent=2, default=str)
            print(text)
            if args.out:
                Path(args.out).write_text(text + "\n")
            assert v["validation_status"] == "valid", v["validation_findings"]
        finally:
            for directory in (before, candidate):
                git(root, "worktree", "remove", "--force", str(directory))


if __name__ == "__main__":
    main()
