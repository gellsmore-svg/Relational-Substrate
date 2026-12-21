"""HISTORY: describes the manuscript at 865322c and does not pass on a later one. Current: build_v292_register.py.

Build the revision 2.9.1 model-to-manuscript register (books/v2/analysis/v2.9.1-model-to-manuscript-register.md).

Inputs (all in this repository):
- v2.9.1-living-view-inventory.json: the 554 operations validated by
  meta/iomr-inputs/rs/rehearse_cbo291_living_view.py, with the 13 record revisions folded in
  (regenerate with cbo291_living_view_inventory.py);
- meta/iomr-model/nodes/records.json: the canonical model;
- meta/iomr-inputs/rs/appendix-e-main-register.json: the captured 2.8.2 Appendix E rows;
- books/v2/manuscript/*.md: the manuscript.
Fails if any record or question has no disposition, or if any FIDELITY phrase (the words that carry a
revised or new record's meaning) is missing from its file: a link to a passage that has lost the meaning
is not counted as coverage.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MS = ROOT / "books/v2/manuscript"
APPE = (MS / "23-appendix-e-ontology.md").read_text()
inv = json.loads((Path(__file__).parent / "v2.9.1-living-view-inventory.json").read_text())
canon = json.loads((ROOT / "meta/iomr-model/nodes/records.json").read_text())
canon = canon if isinstance(canon, list) else canon.get("records", canon)
rows = {r["id"]: r for r in json.loads((ROOT / "meta/iomr-inputs/rs/appendix-e-main-register.json").read_text())["rows"]}

REV = {
    "canonical": "canonical model at RS 26e8ba2 (unchanged on main 19232ed)",
    "m27-m28": "M2.7/M2.8 combined input (Slice 1 97fe478 + #25 752c1ae + #27/#28 71752a3), 453 ops",
    "rs30": "RS #30 branch head 4c9c68a (epistemic boundary)",
    "rs31": "RS #31 merged 19232ed (+ cbo29 amendments)",
    "cbo291": "CBO 2.9.1 author-directed refinement, cbo291-author-refinement-candidate-input.json (source 7824585), 50 ops incl. 13 revisions",
}

def appe_line(text):
    plain = APPE.replace("**", "")
    i = plain.find(text.replace("**", ""))
    if i < 0:
        return None
    line = plain[:i].count("\n") + 1
    sect = [m for m in re.finditer(r"^## (E\.\d+)", plain, re.M) if m.start() < i]
    return f"App E {sect[-1].group(1) if sect else 'E.?'} (line {line})"

# Appendix E rows refined or extended by revision 2.9 (still current; refinement recorded)
REFINED = {
    "Four relations across categories": "refined to six relations (E.13; Ch 1, Ch 17)",
    "Succession: the directed relational order": "refined by the 9 Dec author direction (E.13; Ch 6)",
    "The spiritual and moral order is prior in being and purpose": "developed for light/representation (E.13; Ch 17)",
    "Redemption fulfils the original intention": "developed as conformity to the image (E.13; Ch 16)",
    "The Fall corrupts the orientation of B3 capabilities": "developed (Ch 16)",
    "Actualisation is fundamentally stochastic": "scope question added (E.13 open questions)",
}

MAP = {
    # canonical
    "proposition-created-world": "App E E.2 'God created a real world…'; Ch 1",
    "proposition-relational-primacy": "App E E.2 'Created physical order is relational at its foundation'; Ch 3",
    "proposition-runtime-order": "App E E.2/E.10 'Created runtime order'; Ch 3",
    "proposition-admissibility": "App E E.2 'Admissibility (forbidding) is distinct…' (models); Ch 4",
    "proposition-admissibility-created": "App E E.2 same row (created order); Ch 4",
    "proposition-coherence-not-truth": "App E E.2 'A coherent account is thereby true: Rejected'; Ch 2",
    # M2.7/M2.8 newer propositions
    "proposition-rs-b1-light-capability": "App E E.13 'B1 light'; E.2 row; Ch 1, Ch 17",
    "proposition-rs-b1-light-mechanism-open": "App E E.13 'B1 light' (open); E.2 row; Ch 17",
    "proposition-rs-succession-not-originated-by-b1": "App E E.13 'Succession and measured time'; E.2 row; Ch 6",
    "proposition-rs-truth-totality": "App E E.13 'Truth, inquiry and its limits'; E.2 row; Ch 2; Glossary",
    "proposition-rs-reality-accessible": "App E E.13; E.2 row; Ch 2; Glossary",
    "proposition-rs-understanding-incomplete": "App E E.13; E.2 row; Ch 2; Glossary",
    "proposition-rs-coherence-discipline": "App E E.13; E.2 row; Ch 2; Glossary 'Coherence'",
    "proposition-rs-accessible-inaccessible-premise": "App E E.13; E.2 row; Ch 2",
    # rs30
    "proposition-creaturely-inquiry-boundary": "App E E.13 'Truth, inquiry and its limits'; E.2 row; Ch 17, Ch 18",
    # rs31
    "proposition-rs-divine-purpose": "App E E.13; E.2 rows; Ch 16 'The purpose God has stated'",
    "proposition-rs-christ-embodied-revelation": "App E E.13; E.2 row; Ch 16 'The image made visible'",
    "proposition-rs-b3-regeneration-conformity": "App E E.13; E.2 rows; Ch 16 'Born from above', 'Glory still to come'",
    "proposition-rs-ontological-healing": "App E E.13; E.2 row; Ch 16 'Changed into the same image' (no empirical generalisation, 2.9.1); Glossary",
    "proposition-rs-relational-influence": "App E E.13 principle 1; E.2 row; Ch 16 §1",
    "proposition-rs-ontological-recognition": "App E E.13 principle 2; E.2 row; Ch 16 §2 (truth, beauty, rightness; not saving faith); Glossary 'Recognition'",
    "proposition-rs-transformative-conformity": "App E E.13 principle 3; E.2 row; Ch 16 §3 and 'Changed into the same image'",
    "proposition-rs-relational-propagation": "App E E.13 principle 4; E.2 row; Ch 16 §4",
    "proposition-rs-embodied-corroboration": "App E E.13 principle 5; E.2 row; Ch 16 §5",
    "proposition-rs-witness-foundation": "App E E.13 principle 6; E.2 row; Ch 16 §6 (substantive witness in its own right; complementary to Rom 10:17); E.14; Glossary",
    "proposition-rs-endurance-chain": "App E E.13 'Transformative endurance' (six elements); E.2 row; Ch 16 'From tribulation to hope'; Ch 15 note",
    "proposition-rs-endurance-reception": "App E E.13 'Endurance and capacity to receive'; E.2 row; Ch 16 'Endurance and receiving'; Glossary 'Capacity to receive'",
    "proposition-rs-creation-light-heart": "App E E.13 '2 Corinthians 4:6'; E.2 row; Ch 17 'The God who commanded the light' (verse states the correspondence only)",
    "proposition-rs-representation-direction": "App E E.13 'Two directions'; E.2 row; Ch 17; Ch 1 note",
    "proposition-rs-light-representation": "App E E.13; E.2 row; Ch 17 'Why language alone cannot settle it'; 'A wider programme'",
    "proposition-rs-manifestation-interface": "App E E.13 concept 7; E.2 row; Ch 17 concept 7 and 'At the edge of what appears'",
    "proposition-rs-darkness-hidden-state": "App E E.13 concept 3 (own row); E.2 row (3); Ch 17 concept 3 'An underlying non-manifest relational state'; Ch 1 note; Ch 18; Glossary 'Darkness'",
    "proposition-rs-darkness-rest": "App E E.13 concept 5; E.2 row (5); Ch 17 concept 5 (reconstructed; unresolved, not rejected)",
    "proposition-rs-darkness-entity": "App E E.13 concept 4; E.2 row (4); Ch 17 concept 4",
    "proposition-rs-darkness-concealment": "App E E.13 concept 6; E.2 row (6); Ch 17 concept 6 and 'Darkness around God'; Ch 14 note",
    "policy-cbo-living-model-coverage": "Applied: Preface, Ch 2 (maturity), App E E.2/E.13; this register",
    "requirement-cbo-living-model-coverage": "Implemented by this register (acceptance: stable IDs, exact revision, location, status, gaps; 2.9.1 adds the fidelity check)",
    # cbo291 new records
    "proposition-rs-witness-processes": "App E E.13 principle 6 (limit column); E.2 row; Ch 16 'Seven things, not one'; Glossary 'Witness'",
    "proposition-rs-darkness-optical-absence": "App E E.13 concept 1; E.2 row (1); Ch 17 concept 1",
    "proposition-rs-darkness-created-condition": "App E E.13 concept 2; E.2 row (2); Ch 17 concept 2; Ch 1",
    "proposition-rs-equivalence-distinctions": "App E E.13 'Equivalence, discrimination and access'; E.2 row; Ch 17 same section; Ch 2; Ch 18; Glossary 'Equivalence'",
    "proposition-rs-divine-covering-attenuation": "App E E.13 'Divine covering as attenuation'; E.2 row; Ch 17 'Covering as the attenuation of glory'; Ch 18; Glossary 'Attenuation'",
    "proposition-rs-manifestation-distinctions": "App E E.13 (six distinctions); E.2 row; Ch 17 'Covering as the attenuation of glory'",
    "proposition-rs-hope-consolidation": "App E E.13 'Consolidation and expansion of hope'; E.2 row; Ch 16 'Consolidation and expansion of hope'; Glossary",
    "proposition-rs-hope-expansion": "App E E.13 same; E.2 row; Ch 16 same section; Glossary",
    "proposition-rs-representation-programme": "App E E.13 'A research programme'; E.2 row; Ch 17 'A wider programme'",
    "proposition-rs-alethinos-inquiry": "App E E.13 'Physical light as designed representation' (qualified); E.2 row (rejected generalisation); Ch 17 'The language of \"true\"'",
    "proposition-rs-heavenly-referents": "App E E.13 'The heavenly referent'; E.1 fifth caution; E.2 rows; Ch 17 'Which heaven?'; Ch 18; Glossary 'Heaven'",
    "proposition-rs-third-heaven-dwelling": "App E E.13 'The heavenly referent'; E.2 row; Ch 17 'Which heaven?'; Glossary 'Heaven'",
}

# Words that carry each revised or new record's meaning, and the file (manuscript prefix) that must hold them.
# Asterisks are stripped before matching. A missing phrase fails the build.
FIDELITY = {
    "proposition-rs-witness-foundation": [("16", "substantive ontological witness in its own right"), ("16", "The author does not consider them to be in dissonance"), ("23", "substantive ontological witness")],
    "proposition-rs-witness-processes": [("16", "Seven things, not one"), ("16", "Relational encounter"), ("23", "Seven processes are distinguished")],
    "proposition-rs-ontological-recognition": [("16", "its truth, its beauty and its rightness"), ("16", "that it is saving faith")],
    "proposition-rs-darkness-optical-absence": [("17", "1. Optical absence"), ("23", "Optical absence")],
    "proposition-rs-darkness-created-condition": [("17", "2. A definite condition of created order")],
    "proposition-rs-darkness-hidden-state": [("17", "3. An underlying non-manifest relational state"), ("17", "relational state on the invisible side of the manifestation interface"), ("23", "A definite underlying non-manifest relational state")],
    "proposition-rs-darkness-entity": [("17", "4. A possible entity")],
    "proposition-rs-darkness-rest": [("17", "It does not propose that all activity in the substrate ceases wherever it is dark"), ("17", "unresolved, not rejected")],
    "proposition-rs-darkness-concealment": [("17", "6. Non-manifestation as a structure across categories"), ("17", "does not assert that darkness necessarily is non-manifestation at every level")],
    "proposition-rs-manifestation-interface": [("17", "7. The manifestation interface")],
    "proposition-rs-equivalence-distinctions": [("17", "Observational equivalence does not establish ontological equivalence"), ("02", "observationally equivalent")],
    "proposition-rs-divine-covering-attenuation": [("17", "Covering as the attenuation of glory"), ("23", "Divine covering as attenuation")],
    "proposition-rs-manifestation-distinctions": [("17", "divine glory as manifested"), ("17", "the capacity of a creature to receive")],
    "proposition-rs-endurance-chain": [("16", "So six things are present in the passage"), ("16", "has not been located")],
    "proposition-rs-hope-consolidation": [("16", "The first is consolidation")],
    "proposition-rs-hope-expansion": [("16", "The second is expansion")],
    "proposition-rs-endurance-reception": [("16", "appreciate them and to respond faithfully"), ("16", "Thou therefore endure hardness")],
    "proposition-rs-representation-direction": [("17", "The direction of being")],
    "proposition-rs-light-representation": [("17", "designed representation")],
    "proposition-rs-creation-light-heart": [("17", "But the verse states the correspondence, and only that"), ("17", "light itself that is manifested")],
    "proposition-rs-representation-programme": [("17", "A wider programme")],
    "proposition-rs-alethinos-inquiry": [("17", "does not reliably mark ontological priority")],
    "proposition-rs-heavenly-referents": [("17", "Six referents are therefore kept apart"), ("17", "which no heaven contains")],
    "proposition-rs-third-heaven-dwelling": [("17", "the third heaven is God's heavenly dwelling")],
    "proposition-rs-ontological-healing": [("16", "The book makes no general claim about how often such consequences occur")],
}
_MS_TEXT = {p.name[:2]: p.read_text().replace("*", "") for p in MS.glob("[0-9][0-9]-*.md")}
fidelity_fail = []
for rid, checks in FIDELITY.items():
    for pre, phrase in checks:
        if phrase not in _MS_TEXT[pre]:
            fidelity_fail.append(f"{rid}: '{phrase}' not in {pre}-*")
for k in ["constraint-primary", "nested-stochasticity", "determinism-open", "sustenance-open", "restorative-responsibility",
          "moral-not-stochastic", "sovereign-boundaries", "divine-assessment", "flood-physical", "admissibility-dissonance"]:
    MAP[f"proposition-rs-history-{k}"] = "App E E.13 'Historical inquiry records' (history; later decisions govern); App B"

PROCESS_TYPES = {"Project", "Actor", "System", "Domain", "Realisation", "Linkage", "Foundation",
                 "Intent", "Outcome", "Model", "Requirement", "Policy"}
PROCESS_NOTE = {
    "policy-cbo-readability-first": "Honoured: no length budget (Preface/App B 2.8.2 note); chapters written for comprehension",
    "policy-cbo-foundational-authority": "Honoured: Scripture-first throughout; Ch 16 §5 authority boundary",
    "policy-cbo-no-elevation": "Honoured: status + maturity on every new entry; no promotion by paraphrase",
    "policy-cbo-fairness": "Honoured: rival readings and counter-texts quoted (Ch 16 §6, Ch 17 darkness cases)",
    "requirement-cbo-scripture": "Honoured: text/interpretation/hypothesis separated; KJV verified against Gutenberg #10",
    "requirement-cbo-read-through": "Partly: new chapters read through; full human read-through pending (limitation)",
    "requirement-cbo-pinned-input": "Honoured: tiers brought to 2.9.1 from this manuscript (books/v2/tiers/README.md)",
    "requirement-cbo-sync": "Honoured: glossary, App B, App D, App E, front matter, back cover and tiers synced to 2.9.1",
    "requirement-cbo-release": "Honoured: PR reports what validation proves and does not",
    "intent-rs-coherence-inquiry": "Reworded by #27 (earlier Slice 1 wording superseded, history); reflected in Ch 2 'Truth, reality…'",
    "outcome-rs-coherence-inquiry": "Reworded by #27 (earlier wording superseded, history); reflected in Ch 2",
    "model-rs-coherence-inquiry": "Reworded by #27 (earlier wording superseded, history); Ch 2 'commitment without entrenchment'",
    "requirement-rs-commitment-without-entrenchment": "Content printed: Ch 2; App E E.13",
    "requirement-rs-b1-light-distinction": "Honoured: capability vs manifestation kept (Ch 17; App E E.13)",
    "requirement-rs-temporal-order-measurement-distinction": "Honoured: Ch 6 refinement",
    "requirement-rs-creator-creation-distinction": "Honoured: Ch 16 (no divinisation; 2 Pet 1:4 readings), Ch 17",
}

QMAP = {
    "How much evidential weight": "App E E.12 open questions (expectation question)",
    "Which terminology and B2 boundaries": "Editorial; analysis/v2.8.2-author-decisions.md (pending, carried forward)",
    "Should the collaborative correction": "Editorial; analysis/v2.8.2-author-decisions.md (pending, carried forward)",
    "Does a creative act change admissibility": "App E E.12 open questions (carried forward)",
    "What is the intended scope of fundamentally stochastic": "App E E.13 open questions (added in 2.9: was a gap)",
    "What may engineered systems": "App E E.12 open questions",
    "Which evidence substitutions": "Editorial review question; not ontology content",
    "What has had a full human readability pass": "Editorial; this revision: new chapters only; tiers not refreshed (limitation)",
    "How should post-Fall animal mortality": "App E E.10 open questions (fossil-record interface)",
    "How do restoration of the original imago Dei": "App E E.13 open questions; Ch 16 'Born from above'",
    "What are the grounds and limitations of recognition": "App E E.13 open questions; Ch 16 §2",
    "Which aspects of Romans 5": "App E E.13 open questions; Ch 16 'Endurance and receiving'",
    "What distinguishes designed representation": "App E E.13 open questions; Ch 17",
    "Can darkness be distinguished": "App E E.13 open questions; Ch 17 'Six candidates'",
    "What would discriminate an inaccessible": "App E E.13 open questions; Ch 17 'At the edge of what appears'",
    "Does Ed's current relationship model": "App E E.13 'Independent evidence: Ed'; App D (Ed Work B not done)",
    "How are canonical and pending overlays": "App E E.13 open questions + governance barriers; this register",
    "Do the seven darkness concepts": "App E E.14 open questions; Ch 17 'Seven concepts of darkness'",
    "If an underlying relational state were observationally equivalent": "App E E.14 open questions; Ch 17 'Equivalence, discrimination and access' and 'At the edge of what appears'",
    "Might divine covering represent": "App E E.14 open questions; Ch 17 'Covering as the attenuation of glory'",
    "How are the growth (expansion) and consolidation": "App E E.14 open questions; Ch 16 'How the two relate'",
    "Which biblical uses of 'heaven'": "App E E.14 open questions; Ch 17 'Which heaven?'",
    "Which material realities beyond light": "App E E.14 open questions; Ch 17 'A wider programme'",
    "Should Ed's cross-domain correspondence mandate extend": "App E E.14 'Ed' (addendum at Ed f361342); App D",
}

out, missing = [], []
def row(*cells): out.append("| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |")

ops = [x for x in inv if x["op"] in ("add_record",)]
recs = [("canonical", r["id"], r["type"], r.get("name"), r.get("status"), "", "") for r in canon]
recs += [(x["overlay"] + (" (revised 2.9.1)" if x.get("revised_in") else ""), x["id"], x["type"], x.get("name"), x.get("status"), x.get("statement_type") or "", x.get("adoption") or "") for x in ops]

out += ["# Revision 2.9.1 — model-to-manuscript register", "",
        "Generated by `build_v291_register.py`. Every record of the canonical model and of the reconciled candidate view validated for this revision (`meta/iomr-inputs/rs/cbo291-living-view-rehearsal.json`) is listed with its location in the manuscript or its explicit disposition. **Listing is not adoption.** Model status `proposed` and `planned` are SCL lifecycle states; the book's status and maturity are in Appendix E.", "",
        "## Sources and exact revisions", ""]
for k, v in REV.items():
    out.append(f"- **{k}**: {v}")
out += ["- SCL service: reviewed main `5823304`; validation `valid`, 0 findings, 554 operations, candidate revision `81e065df84d3…`, proposal revision `b43561f2…`, on the disposable scratch base `ec45a60e…` (SCL #103 option D); no approval. The 2.9 receipt (504 ops, candidate `ea0c21434cba…`) is kept as history. Live model revision `d87884ca…`: `projection.missing`.",
        "- Ed (independent evidence): `or-hoshekh` b19470b, `ra` 3a3ae20, `lev` 3a3ae20, `breath-and-life` ccfd50a, mandate b9ae201 and addendum f361342 (Work A/B and A5-A9/B8 not done).", "",
        "## Records", "", "Records revised in 2.9.1 are marked *(revised 2.9.1)*; their location was re-checked for meaning, and the phrases that carry it are verified by the fidelity check below.", "", "| Overlay | Record | Type | Model status | Statement / adoption (model) | Manuscript location or disposition |", "| --- | --- | --- | --- | --- | --- |"]
counts = {"printed": 0, "process": 0}
for ov, rid, typ, name, st, stype, adopt in recs:
    loc = None
    if rid.startswith("proposition-cbo-e-"):
        r = rows.get(rid.replace("proposition-", ""))
        loc = appe_line(r["statement"]) if r else None
        if loc:
            for key, note in REFINED.items():
                if r["statement"].replace("**", "").startswith(key):
                    loc += f"; {note}"
    elif rid in MAP:
        loc = MAP[rid]
    elif typ in PROCESS_TYPES:
        loc = "Process/governance record (how the book is made; not ontology content). " + PROCESS_NOTE.get(rid, "No manuscript content required.")
        counts["process"] += 1
    if not loc:
        missing.append(rid); loc = "**UNMAPPED**"
    elif not loc.startswith("Process"):
        counts["printed"] += 1
    row(ov, f"`{rid}`", typ, st, f"{stype}/{adopt}".strip("/"), loc)

out += ["", "## Open questions", "", "| Overlay | Question | Blocks | Location |", "| --- | --- | --- | --- |"]
for x in inv:
    if x["op"] == "add_question":
        loc = next((v for k, v in QMAP.items() if x["question"].startswith(k)), None)
        if not loc:
            missing.append(x["question"][:60]); loc = "**UNMAPPED**"
        row(x["overlay"], x["question"], x.get("blocks"), loc)

rels = [x for x in inv if x["op"] == "add_relationship"]
out += ["", "## Relationships", "", f"{len(rels)} relationships are carried by the validated view. They are not printed individually; the dependency structure they record is reflected in the order and cross-references of Appendix E.13 and Chapters 16–17 (for example, principle 4 depends on principles 2 and 3; the darkness rest hypothesis depends on the manifestation interface).", "",
        "| Overlay | Relationship | Type | From | To |", "| --- | --- | --- | --- | --- |"]
for x in rels:
    row(x["overlay"], f"`{x.get('id')}`", x.get("type"), x.get("source"), x.get("target"))

out += ["", "## Semantic fidelity check", "",
        f"{sum(len(v) for v in FIDELITY.values())} phrases across {len(FIDELITY)} revised or new records were checked against the manuscript (asterisks ignored). A traceability link counts as coverage only if the words that carry the record's meaning are present where the link points.",
        f"- Failures: {len(fidelity_fail)}." + ("" if not fidelity_fail else " " + "; ".join(fidelity_fail)),
        "- 2.9 attenuation corrected: `proposition-rs-darkness-hidden-state` was mapped in 2.9 to 'a definite condition of created order' (Ch 17 candidate 2), which lost its meaning (a state on the non-manifest side of the interface). It now has its own concept, row and passage.",
        "", "## Conflicts, dissonance and gaps", "",
        "- **Principle 6 vs Romans 10:17** — the 2.9 dissonance is withdrawn: the author's stated position (2.9.1) is that witness from being and faith through hearing are complementary; recorded as history in App E E.14.",
        "- **Darkness rest vs physical description** — the 2.9 verdict applied to a reading the author did not propose; the hypothesis is unresolved, not rejected (Ch 17 concept 5; App E E.14).",
        "- **Darkness as hidden state: receiver question** — open (for which receiver darkness is the manifestation); coherence reassessment X2.",
        "- **Alethinos** — John 1:9's contrast is with John the Baptist; the discriminator is narrowed (Ch 17).",
        "- **Ch 14 'that darkness misused'** — kept as the book's interpretation beside the seven concepts (Ch 14 note).",
        "- **Ch 1 'real condition' reading** — now concept 2; author's 9 Dec request to map grounds recorded.",
        "- **#31 input defects** — six reconciliation amendments (`meta/iomr-inputs/rs/cbo29-living-view-amendments.json`), unchanged in 2.9.1; one is an inferred `specifies` link awaiting author review.",
        "- **Superseded** — Slice 1 wording of the RS primary intent, outcome and process model (superseded by #27; history only). The 2.9.1 revisions are `update_record` patches: SCL keeps each record's previous digest and provenance.",
        "", "## Summary", "",
        f"- Records: {len(recs)} ({len(canon)} canonical, {len(ops)} candidate). Ontology records located in the manuscript: {counts['printed']}. Process/governance records with disposition: {counts['process']}.",
        f"- Questions: {sum(1 for x in inv if x['op']=='add_question')}. Relationships: {len(rels)}.",
        f"- Unmapped: {len(missing)}."]
(Path(__file__).parent / "v2.9.1-model-to-manuscript-register.md").write_text("\n".join(out) + "\n")
print("\n".join(out[-4:]))
if missing or fidelity_fail:
    print("UNMAPPED:", missing, "FIDELITY:", fidelity_fail); sys.exit(1)
