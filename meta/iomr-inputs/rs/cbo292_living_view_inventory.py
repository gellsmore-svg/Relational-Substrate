"""Write the record inventory of the CBO 2.9.2 living view (no SCL write, no proposal).

The 2.9 inventory (504 operations, rebuilt exactly as cbo29_living_view_inventory.py does) followed by the
2.9.1 refinement (cbo291-author-refinement-candidate-input.json). Records revised by an ``update_record``
patch keep their identity and overlay of origin; their current name and description are those after the
patch, and ``revised_in`` says so. Used by books/v2/analysis/build_v292_register.py.
The 2.9.2 corrections (cbo292-corrective-candidate-input.json) follow in the same way.
Run: ``python3 cbo292_living_view_inventory.py > ../../../books/v2/analysis/v2.9.2-living-view-inventory.json``
"""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rehearse_cbo29_living_view as r  # noqa: E402

root = HERE.parents[2]
with TemporaryDirectory() as tmp:
    m27 = r.load_m27(root, Path(tmp))
head = r.git(root, "rev-parse", r.BOUNDARY_BRANCH).strip()
boundary = json.loads(r.git(root, "show", f"{head}:{r.BOUNDARY_INPUT}"))["changes"]
intent = json.loads(r.git(root, "show", f"{r.INTENT_COMMIT}:{r.INTENT_INPUT}"))["changes"]
amend = json.loads((HERE / "cbo29-living-view-amendments.json").read_text())
boundary, intent = r.apply_amendments(amend, {"rs30": boundary, "rs31": intent})
refinement = json.loads((HERE / "cbo291-author-refinement-candidate-input.json").read_text())["changes"]

corrective = json.loads((HERE / "cbo292-corrective-candidate-input.json").read_text())["changes"]
REVISING = ("cbo291", "cbo292")


def record_item(label, rec):
    md = rec.get("metadata", {})
    ep = md.get("epistemic", {})
    return {"overlay": label, "op": "add_record", "id": rec.get("id"), "type": rec.get("type"), "name": rec.get("name"),
            "status": rec.get("status"), "description": rec.get("description"), "basis": md.get("basis"),
            "roles": ep.get("roles"), "statement_type": ep.get("statement_type"), "adoption": ep.get("adoption"),
            "applicability": ep.get("applicability")}


out, by_id = [], {}
for label, part in (("m27-m28", m27), ("rs30", boundary), ("rs31", intent), ("cbo291", refinement),
                    ("cbo292", corrective)):
    for c in part:
        if c["op"] == "update_record" and label not in REVISING:
            out.append({"overlay": label, "op": c["op"]})  # canonical-record updates, listed as in 2.9
            continue
        if c["op"] == "update_record":
            item = by_id[c["id"]]  # every 2.9.1 revision targets a record already in the view
            patch = c["patch"]
            ep = (patch.get("metadata") or {}).get("epistemic") or {}
            for key in ("name", "description"):
                if key in patch:
                    item[key] = patch[key]
            for key in ("roles", "statement_type", "adoption"):
                if key in ep:
                    item[key] = ep[key]
            item["revised_in"] = label
            continue
        item = {"overlay": label, "op": c["op"]}
        if "record" in c:
            item = record_item(label, c["record"])
            by_id[item["id"]] = item
        elif "relationship" in c:
            rel = c["relationship"]
            item.update(id=rel.get("id"), type=rel.get("type"), source=rel.get("from"), target=rel.get("to"))
        elif "question" in c:
            q = c["question"]
            item.update(question=q.get("Question"), blocks=q.get("Blocks"), qstatus=q.get("Status"))
        elif "source" in c:
            item.update(source=c["source"])
        out.append(item)
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
