"""Opus independent rehearsal: governed projection patch on the actual RS model (disposable copy)."""
import hashlib, json, shutil, sys, glob
from pathlib import Path
R = Path(sys.argv[1]); out = {}
from scl.service import ModelService
from scl.approval import ReviewerApproval
from scl.governance import verify_transition
REVIEWER = "opus-synthetic-rehearsal-reviewer (not the owner; disposable copy only)"
work = R / "work"; shutil.rmtree(work, ignore_errors=True); shutil.copytree(R / "base", work)
svc = ModelService(work, approval=ReviewerApproval())
mm_path = work / json.loads((work / "imk.json").read_text())["model"] / "metamodel.json"
def files(root):
    m = json.loads((root / "imk.json").read_text())["model"]
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((root / m).rglob("*.json"))}
def refs(root):
    m = json.loads((root / "imk.json").read_text())["model"]; links = []
    for f in sorted(glob.glob(str(root / m / "relationships" / "*.json"))): links += json.loads(Path(f).read_text())
    return [l for l in links if l.get("type") == "references"]
# 1. exact revisions
out["1_base"] = {"model_revision": svc.execute("get_model_revision")["model_revision"],
                 "metamodel_sha256": hashlib.sha256(mm_path.read_bytes()).hexdigest(),
                 "validate_model": [(f["rule"], f["message"][:120]) for f in svc.execute("validate_model")["findings"]]}
before_files = files(work); before_refs = refs(work)
out["4_pins_before"] = [{"id": l["id"], "pin": l.get("pin")} for l in before_refs]
realisations = sorted({l["from"] for l in before_refs})
foundations = sorted({l["to"] for l in before_refs})
def contexts(s):
    views = {}
    for rz in realisations:
        for fd in foundations:
            r = s.execute("get_record", record_id=fd, realisation=rz)
            d = r.get("data") or {}
            ctx = dict(d.get("context") or {}); ctx.pop("time", None)
            views[f"{rz}->{fd}"] = {"status": r["status"], "record": d.get("record"), "context": ctx,
                                    "findings": [f["rule"] for f in r.get("findings") or []]}
    return views
before_ctx = contexts(svc)
# 2. planner
plan = svc.execute("plan_metamodel_migration")
pp = (plan.get("data") or {}).get("projection_patch")
out["2_planner"] = {"status": plan["status"], "steps": (plan.get("data") or {}).get("steps"), "projection_patch": pp,
                    "findings": plan.get("findings")}
if not pp or not pp.get("change"):
    out["result"] = "planner refused"; print(json.dumps(out, indent=1, default=str)); sys.exit(0)
change = pp["change"]
# 5-6. propose, preview, synthetic approval, commit
rev = out["1_base"]["model_revision"]
prop = svc.execute("propose_change", title="Rehearsal: governed semantic projection patch", changes=[change],
                   expected_revision=rev, origin="human-authored", author="opus-rehearsal")
pd = prop["data"]; pid = pd["proposal_id"]
pv = svc.execute("preview_change", proposal_id=pid, reviewer=REVIEWER)["data"]
ap = svc.execute("approve_change", proposal_id=pid, identity=REVIEWER, expected_revision=rev)
cm = svc.execute("commit_change", proposal_id=pid, expected_revision=rev)
out["6_transition"] = {"proposal_id": pid, "proposal_revision": pd["proposal_revision"], "validation": pd["validation_status"],
                       "preview_candidate": pv["approval_payload"].get("candidate_revision"), "approve": ap["status"],
                       "commit": cm["status"], "committed_revision": (cm.get("data") or {}).get("committed_revision"),
                       "commit_findings": cm.get("findings")}
# 3. exact schema delta
after_bytes = mm_path.read_bytes(); base_bytes = (R / "base" / mm_path.relative_to(work)).read_bytes()
a, b = json.loads(base_bytes), json.loads(after_bytes)
out["3_schema_delta"] = {"added_keys": sorted(set(b) - set(a)), "removed_keys": sorted(set(a) - set(b)),
                         "changed_keys": sorted(k for k in a if k in b and a[k] != b[k]),
                         "base_sha256": change["base_sha256"], "candidate_sha256": change["candidate_sha256"],
                         "written_sha256": hashlib.sha256(after_bytes).hexdigest(),
                         "prefix_bytes_preserved": after_bytes.startswith(base_bytes.rstrip()[:-1].rstrip()),
                         "foundations_scope": change["foundations"]}
after_files = files(work)
out["semantic_files_changed"] = sorted(k for k in after_files if before_files.get(k) != after_files[k])
# 4-5. pins and meaning
svc2 = ModelService(work, approval=ReviewerApproval())
out["4_pins_preserved"] = [{"id": l["id"], "pin": l.get("pin")} for l in refs(work)] == out["4_pins_before"]
after_ctx = contexts(svc2)
out["5_reference_meaning"] = {"views": len(before_ctx), "identical": before_ctx == after_ctx,
                              "differences": [k for k in before_ctx if before_ctx[k] != after_ctx[k]],
                              "statuses_before": sorted({v["status"] for v in before_ctx.values()})}
# 7. trusted replay + unreviewed hand edit
out["7_replay"] = [(f.rule, f.message[:140]) for f in verify_transition(R / "base", work, ReviewerApproval())]
hand = R / "hand"; shutil.rmtree(hand, ignore_errors=True); shutil.copytree(R / "base", hand)
(hand / mm_path.relative_to(work)).write_bytes(after_bytes)
out["7_hand_edit"] = [(f.rule, f.message[:140]) for f in verify_transition(R / "base", hand, ReviewerApproval())][:2]
out["after_model_revision"] = svc2.execute("get_model_revision")["model_revision"]
out["after_validate_model"] = [(f["rule"], f["message"][:120]) for f in svc2.execute("validate_model")["findings"]]
# 8-9. rebase assembled proposal
inp = json.loads((work / "meta/iomr-inputs/rs/slice-01-assembled-review-input.json").read_text())
out["input_sha256"] = hashlib.sha256((work / "meta/iomr-inputs/rs/slice-01-assembled-review-input.json").read_bytes()).hexdigest()
asm = svc2.execute("propose_change", title=inp.get("title", "Slice 1 assembled") + " [rehearsal rebase]", changes=inp["changes"],
                   expected_revision=out["after_model_revision"], author="opus-rehearsal")
ad = asm.get("data") or {}
apid = ad.get("proposal_id")
pv2 = svc2.execute("preview_change", proposal_id=apid, limit=5).get("data") or {} if apid else {}
cov = svc2.execute("get_intent_coverage", proposal_id=apid, limit=100).get("data") or {} if apid else {}
items = (cov.get("intents") or {}).get("items", [])
out["9_rebased"] = {"status": asm["status"], "findings": [(f["rule"], f.get("record_id")) for f in asm.get("findings") or []],
                    "proposal_revision": ad.get("proposal_revision"), "validation": ad.get("validation_status"),
                    "validation_findings": [(f["rule"], f.get("record_id"), f["message"][:100]) for f in ad.get("validation_findings") or []][:10],
                    "changes": len(inp["changes"]), "foundation_change_flags": sum(1 for c in inp["changes"] if c.get("foundation_change")),
                    "candidate": (pv2.get("approval_payload") or {}).get("candidate_revision"), "destructive": pv2.get("destructive_changes"),
                    "intents": len(items), "traceable": sum(i["traceable"] for i in items), "cycles": len(cov.get("cycles", []))}
print(json.dumps(out, indent=1, default=str))
