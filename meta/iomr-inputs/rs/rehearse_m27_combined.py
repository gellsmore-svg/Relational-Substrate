"""Check both candidate overlays against one disposable Relational Substrate model."""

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
HISTORY = "752c1ae7ba579d534ac740a8910680d268a1e121"
CLARIFICATION = "71752a3408284ad556e8efeb18020ab0dcdac978"
INPUT = "meta/iomr-inputs/rs/slice-01-truth-reality-candidate-input.json"
WORDING = {"intent-rs-coherence-inquiry", "outcome-rs-coherence-inquiry", "model-rs-coherence-inquiry"}


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True)


def combined(root, scratch):
    history_file = scratch / "historical_overlay.py"
    history_file.write_text(git(root, "show", f"{HISTORY}:scripts/rehearse-m26-slice.py"))
    spec = importlib.util.spec_from_file_location("historical_overlay", history_file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    original, historical = module.verified_input(root)
    base = json.loads(original)["changes"]
    clarified = json.loads(git(root, "show", f"{CLARIFICATION}:{INPUT}"))["changes"]
    assert (len(base), len(historical), len(clarified)) == (443, 447, 449)
    changed = set()
    for i, before in enumerate(base):
        after = clarified[i]
        if before != after:
            identity = after.get("record", {}).get("id")
            if identity not in WORDING or historical[i] != before:
                raise ValueError(f"Conflicting overlay at operation {i}.")
            historical[i] = after
            changed.add(identity)
    assert changed == WORDING
    return historical + clarified[len(base):]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scl-ref", required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]
    reviewer = "disposable M2.7 test fixture"
    with TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        changes = combined(root, scratch)
        assert len(changes) == 453
        before, candidate = scratch / "before", scratch / "candidate"
        for directory in (before, candidate):
            git(root, "worktree", "add", "--detach", str(directory), REVIEW_BASE)
        try:
            source = Path("meta/iomr-inputs/rs/author-truth-reality-clarification-2026-12-10.md")
            (candidate / source).write_text(git(root, "show", f"{CLARIFICATION}:{source}"))
            svc = ModelService(candidate, approval=ReviewerApproval())
            revision = svc.execute("get_model_revision")["model_revision"]
            plan = svc.execute("plan_metamodel_migration")["data"]["projection_patch"]
            assert not plan["findings"], plan
            p = svc.execute("propose_change", title="Disposable projection test fixture", changes=[plan["change"]],
                            expected_revision=revision, origin="ai-inferred", author="M2.7 test")
            proposal = p["data"]["proposal_id"]
            approval = svc.execute("approve_change", proposal_id=proposal, identity=reviewer, expected_revision=revision)
            assert approval["status"] == "ok", approval
            result = svc.execute("commit_change", proposal_id=proposal, expected_revision=revision)
            assert result["status"] == "ok", result
            replay = verify_transition(before, candidate, ReviewerApproval())
            assert not replay, replay
            repaired = svc.execute("get_model_revision")["model_revision"]
            p = svc.execute("propose_change", title="Combined historical and truth/reality candidate",
                            changes=changes, expected_revision=repaired,
                            origin="ai-inferred", author="M2.7 test")
            assert p["status"] == "ok", p["findings"]
            preview = svc.execute("preview_change", proposal_id=p["data"]["proposal_id"], limit=1)
            assert preview["status"] == "ok", preview["findings"]
            v = preview["data"]
            print(json.dumps({
                "service": args.scl_ref, "refused_legacy_views": plan["unresolvable_pins"],
                "review_base": REVIEW_BASE, "historical_overlay": HISTORY, "truth_reality_overlay": CLARIFICATION,
                "operation_count": len(changes), "repaired_scratch_revision": repaired,
                "trusted_scratch_replay": "valid", "proposal_revision": v["proposal_revision"],
                "candidate_revision": (v.get("approval_payload") or {}).get("candidate_revision"),
                "validation": v["validation_status"], "findings": v["validation_findings"],
                "approval_verified_for_candidate": v["approval_verified"],
            }, indent=2))
            assert v["validation_status"] == "valid", v["validation_findings"]
        finally:
            for directory in (before, candidate):
                git(root, "worktree", "remove", "--force", str(directory))


if __name__ == "__main__":
    main()
