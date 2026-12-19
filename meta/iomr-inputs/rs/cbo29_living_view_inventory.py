"""Write the record inventory of the reconciled CBO 2.9 living view (no SCL write, no proposal).

Rebuilds exactly the 504 operations validated by rehearse_cbo29_living_view.py and lists every
record, relationship and question with its overlay of origin, for the model-to-manuscript register.
"""
import json, sys
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0, str(Path(__file__).parent))
import rehearse_cbo29_living_view as r  # noqa: E402

root = Path(__file__).resolve().parents[3]
with TemporaryDirectory() as tmp:
    m27 = r.load_m27(root, Path(tmp))
head = r.git(root, "rev-parse", r.BOUNDARY_BRANCH).strip()
boundary = json.loads(r.git(root, "show", f"{head}:{r.BOUNDARY_INPUT}"))["changes"]
intent = json.loads(r.git(root, "show", f"{r.INTENT_COMMIT}:{r.INTENT_INPUT}"))["changes"]
amend = json.loads((Path(__file__).parent / "cbo29-living-view-amendments.json").read_text())
boundary, intent = r.apply_amendments(amend, {"rs30": boundary, "rs31": intent})
out = []
for label, part in (("m27-m28", m27), ("rs30", boundary), ("rs31", intent)):
    for c in part:
        item = {"overlay": label, "op": c["op"]}
        if "record" in c:
            rec = c["record"]; md = rec.get("metadata", {}); ep = md.get("epistemic", {})
            item.update(id=rec.get("id"), type=rec.get("type"), name=rec.get("name"), status=rec.get("status"),
                        description=rec.get("description"), basis=md.get("basis"), roles=ep.get("roles"),
                        statement_type=ep.get("statement_type"), adoption=ep.get("adoption"),
                        applicability=ep.get("applicability"))
        elif "relationship" in c:
            rel = c["relationship"]; item.update(id=rel.get("id"), type=rel.get("type"), source=rel.get("from"), target=rel.get("to"))
        elif "question" in c:
            q = c["question"]; item.update(question=q.get("Question"), blocks=q.get("Blocks"), qstatus=q.get("Status"))
        elif "source" in c:
            item.update(source=c["source"])
        out.append(item)
json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
