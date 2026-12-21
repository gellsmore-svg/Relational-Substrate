"""Build the revision 2.9.2 model-to-manuscript register (books/v2/analysis/v2.9.2-model-to-manuscript-register.md).

Inputs (all in this repository):
- v2.9.2-living-view-inventory.json: the 569 operations validated by
  meta/iomr-inputs/rs/rehearse_cbo292_living_view.py, with the record revisions folded in
  (regenerate with cbo292_living_view_inventory.py);
- meta/iomr-model/nodes/records.json: the canonical model;
- meta/iomr-inputs/rs/appendix-e-main-register.json: the captured 2.8.2 Appendix E rows;
- books/v2/manuscript/*.md: the manuscript.

Four things are reported apart, because none shows the next:
- inventoried: the record has a place or a stated disposition;
- narratively developed: the place is in a chapter or the glossary, and not in Appendix E alone;
- semantically checked: words chosen by a reader as carrying the meaning are present at that place;
- relationship checked: words chosen by a reader as stating the relationship, in its direction, are present.
The last two are selective. A phrase that is present shows that a stated meaning has not been lost. It does
not show that the passage is right, or that the rest of the record is represented.

Run: python3 books/v2/analysis/build_v292_register.py [--check]
Fails if a record or question has no disposition, if a phrase is missing, if a status differs from the model's in
a way not listed here, or (--check, which writes nothing) if the register is out of date.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MS = ROOT / "books/v2/manuscript"
APPE = (MS / "23-appendix-e-ontology.md").read_text()
inv = json.loads((Path(__file__).parent / "v2.9.2-living-view-inventory.json").read_text())
canon = json.loads((ROOT / "meta/iomr-model/nodes/records.json").read_text())
canon = canon if isinstance(canon, list) else canon.get("records", canon)
rows = {r["id"]: r for r in json.loads((ROOT / "meta/iomr-inputs/rs/appendix-e-main-register.json").read_text())["rows"]}

REV = {
    "canonical": "canonical model at RS 26e8ba2 (unchanged on main 19232ed)",
    "m27-m28": "M2.7/M2.8 combined input (Slice 1 97fe478 + #25 752c1ae + #27/#28 71752a3), 453 ops",
    "rs30": "RS #30 branch head 4c9c68a (epistemic boundary)",
    "rs31": "RS #31 merged 19232ed (+ cbo29 amendments)",
    "cbo291": "CBO 2.9.1 author-directed refinement, cbo291-author-refinement-candidate-input.json (source 7824585), 50 ops incl. 13 revisions",
    "cbo292": "CBO 2.9.2 corrections after the whole-book review, cbo292-corrective-candidate-input.json (source 450ca06), 15 ops incl. 6 revisions",
    "cbo295": "CBO 2.9.5 darkness-ontology correction, cbo295-darkness-ontology-input.json (source b4fc83b), 13 ops incl. 12 record revisions; rehearsed in the 589-operation living view",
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
    "proposition-rs-darkness-hidden-state": "App E E.13 concept 3 (own row); E.2 row (3); Ch 17 concept 3 'Manifestation through the non-manifest physical order'; Ch 1 note; Ch 18; Glossary 'Darkness' (corrected 2.9.5)",
    "proposition-rs-darkness-rest": "App E E.13 concept 5; E.2 row (5); Ch 17 concept 5 (rest may characterise darkness; unresolved, not rejected; corrected 2.9.5)",
    "proposition-rs-darkness-entity": "App E E.13 concept 4; E.2 row (4); Ch 17 concept 4 (exact mode of being open; positive ontology held; corrected 2.9.5)",
    "proposition-rs-darkness-concealment": "App E E.13 concept 6; E.2 row (6); Ch 17 concept 6 and 'Darkness around God'; Ch 14 note",
    "policy-cbo-living-model-coverage": "Applied: Preface, Ch 2 (maturity), App E E.2/E.13; this register",
    "requirement-cbo-living-model-coverage": "Implemented by this register (acceptance: stable IDs, exact revision, location, status, gaps; 2.9.1 adds the fidelity check)",
    # cbo291 new records
    "proposition-rs-witness-processes": "App E E.13 principle 6 (limit column); E.2 row; Ch 16 'Seven things, not one'; Glossary 'Witness'",
    "proposition-rs-darkness-optical-absence": "App E E.13 concept 1; E.2 row (1); Ch 17 concept 1 (receiver-level observation, not ontology; corrected 2.9.5)",
    "proposition-rs-darkness-created-condition": "App E E.13 concept 2; E.2 row (2); Ch 17 concept 2; Ch 1 (ontologically real created darkness; corrected 2.9.5)",
    "proposition-rs-equivalence-distinctions": "App E E.13 'Equivalence, discrimination and access'; E.2 row; Ch 17 same section; Ch 2; Ch 18; Glossary 'Equivalence'",
    "proposition-rs-divine-covering-attenuation": "App E E.13 'Divine covering as attenuation'; E.2 row; Ch 17 'Covering as the attenuation of glory'; Ch 18; Glossary 'Attenuation'",
    "proposition-rs-manifestation-distinctions": "App E E.13 (six distinctions); E.2 row; Ch 17 'Covering as the attenuation of glory'",
    "proposition-rs-hope-consolidation": "App E E.13 'Consolidation and expansion of hope'; E.2 row; Ch 16 'Consolidation and expansion of hope'; Glossary",
    "proposition-rs-hope-expansion": "App E E.13 same; E.2 row; Ch 16 same section; Glossary",
    "proposition-rs-representation-programme": "App E E.13 'A research programme'; E.2 row; Ch 17 'A wider programme'",
    "proposition-rs-alethinos-inquiry": "App E E.13 'Physical light as designed representation' (qualified); E.2 row (rejected generalisation); Ch 17 'The language of \"true\"'",
    "proposition-rs-heavenly-referents": "App E E.13 'The heavenly referent'; E.1 fifth caution; E.2 rows; Ch 17 'Which heaven?'; Ch 18; Glossary 'Heaven'",
    "proposition-rs-third-heaven-dwelling": "App E E.13 'The heavenly referent'; E.2 row; Ch 17 'Which heaven?'; Glossary 'Heaven'",
    # cbo292
    "proposition-cbo-e-061": "App E E.2 'God is prior in being…' and E.10 'Priority and dependence' (restated 2.9.2; E.15); Ch 1 'five apart'; Ch 10; Ch 17; Glossary 'Spiritual'",
    "proposition-rs-spiritual-senses": "App E E.15 table; E.2 row; Ch 1 (the five senses); Glossary 'Spiritual'",
    "proposition-rs-heaven-created": "App E E.15; E.2 rows; Ch 1; Ch 3; Ch 17 'Which heaven?'; Glossary 'Spiritual'",
}

# Words that carry each revised or new record's meaning, and the file (manuscript prefix) that must hold them.
# Asterisks are stripped before matching. A missing phrase fails the build.
FIDELITY = {
    "proposition-rs-witness-foundation": [("16", "substantive ontological witness in its own right"), ("16", "The author does not consider them to be in dissonance"), ("23", "substantive ontological witness")],
    "proposition-rs-witness-processes": [("16", "Seven things, not one"), ("16", "Relational encounter"), ("23", "Seven processes are distinguished")],
    "proposition-rs-ontological-recognition": [("16", "its truth, its beauty and its rightness"), ("16", "that it is saving faith")],
    "proposition-rs-darkness-optical-absence": [("17", "1. Insufficient illumination received"), ("23", "Insufficient illumination received")],
    "proposition-rs-darkness-created-condition": [("17", "2. Ontologically real created darkness"), ("17", "darkness is an ontological thing")],
    "proposition-rs-darkness-hidden-state": [("17", "3. Manifestation through the non-manifest physical order"), ("17", "physical darkness may be the manifestation or perceptible consequence of ontologically real darkness"), ("23", "Manifestation through the non-manifest physical order")],
    "proposition-rs-darkness-entity": [("17", "4. The mode of being of darkness"), ("17", "its exact classification remains open")],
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
FIDELITY.update({
    "proposition-rs-spiritual-senses": [("01", "This book keeps five apart"), ("01", "The fifth is the Creator at work in a creature"), ("23", "Five senses are now kept apart")],
    "proposition-rs-heaven-created": [("01", "Heaven and its hosts are created"), ("03", "Heaven, spiritual creatures and human souls are not members of it either, although they are created"), ("17", "Heaven and its hosts are created too")],
    # Inherited records on which much of the book rests, checked for the first time in 2.9.2.
    "proposition-cbo-e-061": [("01", "God is prior in being to everything he made"), ("23", "Moral truth and the purpose of creation are grounded in him")],
    "proposition-cbo-e-004": [("15", "Human death is not humanity's intended created end")],
    "proposition-cbo-e-005": [("15", "So moral agency does not need evil as one of its ingredients")],
    "proposition-cbo-e-012": [("03", "it is not God, and it is not a soul")],
    "proposition-cbo-e-013": [("04", "where only the minimal commitment is needed")],
    "proposition-cbo-e-019": [("06", "That does not settle whether it is the old thing")],
    "proposition-cbo-e-043": [("07", "Distinction, preserved dependency and consequence remain the whole of it")],
    "proposition-cbo-e-063": [("03", "The created runtime order is the operating, non-conscious created order that expresses itself materially")],
    "proposition-cbo-e-089": [("01", "Four relations are kept apart")],
    "proposition-cbo-e-090": [("01", "the wrong is done by means of the speaking, and they are not the same thing")],
    "proposition-cbo-e-094": [("14", "The subjection of creation is God's act")],
    "proposition-cbo-e-101": [("15", "Restoration does not erase history")],
    "proposition-cbo-e-102": [("01", "in view of an intended future whole")],
    "proposition-cbo-e-104": [("18", "It is a property of the creative intention")],
    "proposition-cbo-e-107": [("01", "three introductions of new capability is the author's interpretation")],
    "proposition-cbo-e-108": [("01", "It does not mean the absence of God")],
    "proposition-cbo-e-112": [("10", "Categories are kinds of reality. Domains mark where new capability enters. The two cut across each other")],
    "proposition-cbo-e-114": [("10", "are not derivable from B2, nor from B1 and B2 together")],
    "proposition-cbo-e-129": [("14", "What the Fall corrupted is the orientation of those capabilities")],
    "proposition-cbo-e-154": [("10", "The tiers are levels at which creatures can be investigated")],
    "proposition-cbo-e-155": [("10", "no account observes sufficiency")],
})

# Relationships between propositions. Each phrase was chosen by reading the passage, as the place where the book says that
# the first depends on the second. None means that the passage was read and the book does not say so: both ends are
# present and the dependence is not stated. A relationship not listed here has not been checked.
P = "proposition-rs-"
RELATION = {
    ("b3-regeneration-conformity", "divine-purpose"): ("16", "How does a person begin to be conformed?"),
    ("b3-regeneration-conformity", "christ-embodied-revelation"): ("16", "toward the intended created coherence that Christ displays"),
    ("ontological-healing", "b3-regeneration-conformity"): ("16", "The book gives this progressive transformation a working name"),
    ("ontological-recognition", "relational-influence"): ("16", "When someone meets a greater coherence, a life more fully what a human life was meant to be, they may recognise"),
    ("transformative-conformity", "b3-regeneration-conformity"): ("16", "Spiritual birth is a beginning. Paul speaks of what follows"),
    ("relational-propagation", "transformative-conformity"): ("16", "If a person is being transformed, their capacity to manifest truth may grow"),
    ("relational-propagation", "ontological-recognition"): ("16", "That is principle 2 again, now seen from the side of the one who carries the fragrance"),
    ("embodied-corroboration", "relational-influence"): ("16", "This rests on the first principle"),
    ("witness-foundation", "embodied-corroboration"): ("16", "The sixth principle gathers the others"),
    ("witness-foundation", "witness-processes"): ("16", "The sixth principle concerns the second, third and fourth"),
    ("witness-foundation", "ontological-recognition"): ("16", "Another person who meets that manifestation may recognise something of its truth"),
    ("endurance-reception", "endurance-chain"): ("16", "proposed a connection that Romans 5 does not state on its own"),
    ("endurance-reception", "hope-expansion"): ("16", "Tested character carries hope that is consolidated and expanded. A person so formed may be more able to receive"),
    ("hope-consolidation", "endurance-chain"): ("16", "What happens to hope as it goes through the sequence?"),
    ("hope-expansion", "endurance-chain"): ("16", "What happens to hope as it goes through the sequence?"),
    ("light-representation", "representation-direction"): ("17", "If so, then created light may have been constituted in order to represent"),
    ("light-representation", "creation-light-heart"): ("17", "Those are features of a hypothesis the book is about to examine, and they should not be read back into the verse"),
    ("light-representation", "representation-programme"): ("17", "light and the tabernacle may be two examples of a much wider relationship"),
    ("representation-programme", "representation-direction"): ("17", "That is the ontological direction of the previous sections"),
    ("representation-programme", "heavenly-referents"): ("17", "its precise heavenly referent"),
    ("alethinos-inquiry", "representation-direction"): ("17", "it cannot carry the light hypothesis by itself"),
    ("third-heaven-dwelling", "heavenly-referents"): ("17", "the third heaven, on the author's reading God's heavenly dwelling"),
    ("manifestation-interface", "heavenly-referents"): ("17", "\"non-manifest\" always says which category it means"),
    ("darkness-hidden-state", "manifestation-interface"): ("17", "ontologically real darkness associated with the invisible side of the manifestation interface (concept 7)"),
    ("darkness-hidden-state", "equivalence-distinctions"): ("17", "Suppose the author's ontology made no observable difference from the privation account"),
    ("darkness-rest", "darkness-hidden-state"): ("17", "whether ontologically real darkness, or its relational configuration, might be characterised by rest"),
    ("darkness-rest", "equivalence-distinctions"): ("17", "Concepts 3 and 5 raise a question of method"),
    ("divine-covering-attenuation", "manifestation-distinctions"): ("17", "The hypothesis concerns the second, third and fourth"),
    ("divine-covering-attenuation", "darkness-concealment"): None,
    ("darkness-entity", "manifestation-interface"): None,
    ("darkness-concealment", "representation-direction"): None,
    ("darkness-created-condition", "darkness-optical-absence"): None,
    ("equivalence-distinctions", "proposition-creaturely-inquiry-boundary"): ("17", "That is a possibility to investigate, not an established boundary (Chapter 18)"),
    ("b1-light-capability", "proposition-cbo-e-109"): ("17", "the physical capability for light belongs to B1, introduced in Genesis 1:1"),
    ("b1-light-mechanism-open", "b1-light-capability"): ("17", "How God brought light into manifestation is open"),
    ("proposition-cbo-e-061", "spiritual-senses"): ("01", "The same is not said of heaven, of angels or of souls"),
    ("heavenly-referents", "spiritual-senses"): ("17", "heavenly things, the created heavenly realm and its hosts"),
    ("representation-direction", "spiritual-senses"): ("01", "of God and his purpose, or of heavenly things"),
    ("heaven-created", "spiritual-senses"): ("01", "The third and fourth are creatures"),
}
RELATION = {tuple(x if x.startswith("proposition-") else P + x for x in pair): found for pair, found in RELATION.items()}

# The kind of claim: the model's role for a record, beside the status its Appendix E.2 row gives.
KIND = {"cbo:working-hypothesis": "RS working hypothesis", "cbo:ontological-inference": "Ontological inference", "cbo:working-definition": "Working definition",
        "cbo:theological-constraint": "Scriptural/theological constraint", "cbo:open-question": "Open question", "cbo:mechanism-candidate": "Mechanism candidate",
        "cbo:empirical-observation": "Empirical observation", "cbo:methodological-principle": "Methodological principle"}
STATUS_ROW = {
    "b3-regeneration-conformity": "Image, Fall, Christ the image", "christ-embodied-revelation": "The Incarnation is the embodied revelation", "ontological-healing": "Ontological healing:",
    "relational-influence": "Ontological relational influence", "ontological-recognition": "Ontological recognition of truth", "transformative-conformity": "Transformative conformity",
    "relational-propagation": "Ontological propagation", "embodied-corroboration": "Embodied corroboration", "witness-foundation": "Ontological foundation of Christian witness",
    "endurance-chain": "Romans 5:3–5: tribulation", "endurance-reception": "Ontological growth through endurance", "creation-light-heart": "2 Corinthians 4:6 sets",
    "representation-direction": "The linguistic direction of metaphor", "light-representation": "Physical light is a designed representation", "darkness-optical-absence": "Darkness (1)",
    "darkness-created-condition": "Darkness (2)", "darkness-hidden-state": "Darkness (3)", "darkness-entity": "Darkness (4)", "darkness-rest": "(5) Rest", "darkness-concealment": "(6) Non-manifestation",
    "manifestation-interface": "(7) The manifestation interface", "witness-processes": "Seven processes of witness", "equivalence-distinctions": "Observational, ontological and mechanistic",
    "divine-covering-attenuation": "Divine covering may be", "manifestation-distinctions": "Divine reality, glory as manifested", "hope-consolidation": "Consolidation of hope", "hope-expansion": "Expansion of hope",
    "representation-programme": "Designed representation investigated", "heavenly-referents": "Heavenly referents distinguished", "third-heaven-dwelling": "The third heaven (2 Corinthians",
    "spiritual-senses": "Five senses of spiritual", "heaven-created": "Heaven, spiritual creatures and human souls are created",
}
# Differences found in 2.9.2 and left for the author: neither side is changed to make the check pass.
KNOWN_STATUS = {"b3-regeneration-conformity", "representation-direction", "third-heaven-dwelling", "transformative-conformity",
                "darkness-created-condition", "darkness-entity"}

_MS_TEXT = {p.name[:2]: p.read_text().replace("*", "") for p in MS.glob("[0-9][0-9]-*.md")}
fidelity_fail = []
for rid, checks in FIDELITY.items():
    for pre, phrase in checks:
        if phrase not in _MS_TEXT[pre]:
            fidelity_fail.append(f"{rid}: '{phrase}' not in {pre}-*")
relation_fail = [f"{a} -> {b}: '{found[1]}' not in {found[0]}-*" for (a, b), found in RELATION.items() if found and found[1] not in _MS_TEXT[found[0]]]
_E2 = [tuple(c.strip() for c in line.strip("|").split("|")[:2]) for line in _MS_TEXT["23"].splitlines() if line.startswith("| ") and line.count("|") >= 3]
status_rows, status_fail = [], []
for x in inv:
    rid = x.get("id") or ""
    if x["op"] != "add_record" or not rid.startswith("proposition-"):
        continue
    if rid.startswith("proposition-cbo-e-"):
        captured = rows.get(rid.replace("proposition-", ""))
        text = x["description"] if rid == "proposition-cbo-e-061" else captured["statement"]
        expect, start = captured["source_status"].replace("*", ""), text.replace("*", "")
    else:
        start = STATUS_ROW.get(rid.removeprefix(P))
        expect = KIND.get((x.get("roles") or [""])[0])
        if not start or not expect:
            continue
    found = next((status for claim, status in _E2 if claim.startswith(start)), None)
    same = found is not None and found.startswith(expect)
    status_rows.append((rid, expect, found, same))
    if not same and rid.removeprefix(P) not in KNOWN_STATUS:
        status_fail.append(f"{rid}: model '{expect}', book '{found}'")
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
    "requirement-cbo-read-through": "Partly: changed passages read in context by the assistant; full human read-through pending (limitation)",
    "requirement-cbo-pinned-input": "Honoured: one maintained edition, assembled from books/v2/manuscript; retired editions archived and marked (issue #35)",
    "requirement-cbo-sync": "Honoured: glossary, App B, App D, App E, front matter, back cover, concept graph and generated outputs synced to 2.9.2",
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
    "What has had a full human readability pass": "Editorial; a full human read-through is still to be done (limitation)",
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
    "When was the heavenly realm created": "App E E.15 open questions; E.2 row",
    "Does 'not of this building'": "App E E.15 open questions",
    "Should Ed's cross-domain correspondence mandate extend": "App E E.14 'Ed' (addendum at Ed f361342); App D",
}

out, missing = [], []
def row(*cells): out.append("| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |")

ops = [x for x in inv if x["op"] in ("add_record",)]
recs = [("canonical", r["id"], r["type"], r.get("name"), r.get("status"), "", "") for r in canon]
recs += [(x["overlay"] + ({"cbo291": " (revised 2.9.1)", "cbo292": " (revised 2.9.2)"}.get(x.get("revised_in"), "")), x["id"], x["type"], x.get("name"), x.get("status"), x.get("statement_type") or "", x.get("adoption") or "") for x in ops]

out += ["# Revision 2.9.2 base — current model-to-manuscript register", "",
        "Generated by `build_v292_register.py`. Every record of the canonical model and of the reconciled candidate view validated for revision 2.9.2 (`meta/iomr-inputs/rs/cbo292-living-view-rehearsal.json`) is listed with its location in the manuscript or its explicit disposition. Its darkness fidelity checks and locations were updated in revision 2.9.5 against the separately rehearsed 589-operation view. **Listing is not adoption.** Model status `proposed` and `planned` are SCL lifecycle states; the book's substantive claim status is in Appendix E.", "", "@@LEVELS@@", "",
        "## Sources and exact revisions", ""]
for k, v in REV.items():
    out.append(f"- **{k}**: {v}")
out += ["- SCL service: reviewed main `5823304`; validation `valid`, 0 findings, 569 operations, candidate revision `ea57da72082d…`, proposal revision `0cc412c6dd27…`, on the disposable scratch base `ec45a60e…` (SCL #103 option D); no approval. The 2.9.1 receipt (554 ops, candidate `81e065df84d3…`) and the 2.9 receipt (504 ops, candidate `ea0c21434cba…`) are kept as history. Live model revision `d87884ca…`: `projection.missing`.",
        "- Ed (independent evidence): `or-hoshekh` b19470b, `ra` 3a3ae20, `lev` 3a3ae20, `breath-and-life` ccfd50a, mandate b9ae201 and addendum f361342 ; word study of *alēthinos* and the evidence on the heavens and the upholding of creation, ec58bb0, unreviewed. Positions reasoned from that evidence are Abigail's (PR #16), provisional and not adopted.", "",
        "## Records", "", "Records revised in 2.9.1 or 2.9.2 are marked. *Level* is **I** (inventoried), **N** (also narratively developed) or **S** (also semantically checked).", "", "| Overlay | Record | Type | Model status | Statement / adoption (model) | Manuscript location or disposition | Level |", "| --- | --- | --- | --- | --- | --- | --- |"]
counts = {"printed": 0, "process": 0, "N": 0, "S": 0}
for ov, rid, typ, name, st, stype, adopt in recs:
    loc = None
    if rid.startswith("proposition-cbo-e-") and rid not in MAP:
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
    content = not loc.startswith(("Process", "**"))
    narrative = content and (rid in FIDELITY or bool(re.search(r"\bCh \d|Glossary", loc)))
    counts["N"] += narrative
    counts["S"] += content and rid in FIDELITY
    level = "S" if content and rid in FIDELITY else "N" if narrative else "I"
    row(ov, f"`{rid}`", typ, st, f"{stype}/{adopt}".strip("/"), loc, level)

out += ["", "## Open questions", "", "| Overlay | Question | Blocks | Location |", "| --- | --- | --- | --- |"]
for x in inv:
    if x["op"] == "add_question":
        loc = next((v for k, v in QMAP.items() if x["question"].startswith(k)), None)
        if not loc:
            missing.append(x["question"][:60]); loc = "**UNMAPPED**"
        row(x["overlay"], x["question"], x.get("blocks"), loc)

rels = [x for x in inv if x["op"] == "add_relationship"]
rels = [x for x in inv if x["op"] == "add_relationship"]
content_rels = [x for x in rels if (x.get("source") or "").startswith("proposition-") and (x.get("target") or "").startswith("proposition-")]
def verdict(x):
    key = (x.get("source"), x.get("target"))
    if x not in content_rels:
        return "process"
    if key not in RELATION:
        return "not checked"
    return "stated" if RELATION[key] else "**not stated**"
verdicts = [verdict(x) for x in rels]
absent = [pair for pair in RELATION if not any((x.get("source"), x.get("target")) == pair for x in rels)]
out += ["", "## Relationships", "",
        f"{len(rels)} relationships are carried by the validated view, and all are listed. {len(rels) - len(content_rels)} join process records (intents, outcomes, models, requirements, policies), which the book does not narrate. {len(content_rels)} join propositions. For these, *stated* means that a reader found the words in which the book says that the first rests on the second, and that the words are still there. *Not stated* means that the passages were read and do not say so, although both ends are present. Order of chapters, and the presence of both ends, count for nothing.", "",
        f"Of the {len(content_rels)}: {verdicts.count('stated')} stated, {verdicts.count('**not stated**')} not stated, {verdicts.count('not checked')} not checked.", "",
        "| Overlay | Relationship | Type | From | To | In the book | Where |", "| --- | --- | --- | --- | --- | --- | --- |"]
for x, v in zip(rels, verdicts):
    found = RELATION.get((x.get("source"), x.get("target")))
    row(x["overlay"], f"`{x.get('id')}`", x.get("type"), x.get("source"), x.get("target"), v, f"Ch {int(found[0])}: \"{found[1]}\"" if found else "")

differ = [item for item in status_rows if not item[3]]
out += ["", "## Kind of claim", "",
        f"For {len(status_rows)} propositions the kind of claim in the model was compared with the status in Appendix E.2: {len(status_rows) - len(differ)} agree. The rest are left as they are, for the author:", ""]
for rid, expect, found, _ in differ:
    out.append(f"- `{rid}`: the model has \"{expect}\"; the book has \"{found}\".")

out += ["", "## Semantic check", "",
        f"{sum(len(v) for v in FIDELITY.values())} phrases across {len(FIDELITY)} records were checked against the manuscript (asterisks ignored): the records revised or added in 2.9.1 and 2.9.2, the darkness records corrected in 2.9.5, and inherited records on which much of the book rests. The other content records have not been checked for meaning.",
        f"- Failures: {len(fidelity_fail)}." + ("" if not fidelity_fail else " " + "; ".join(fidelity_fail)),
        "- 2.9 and 2.9.1 attenuation corrected in 2.9.5: the darkness records now distinguish insufficient illumination received, the author's positive ontology of created darkness, manifestation, exact classification and possible rest without reducing darkness to a condition or state.",
        "", "## Conflicts, dissonance and gaps", "",
        "- **Principle 6 vs Romans 10:17** — the 2.9 dissonance is withdrawn: the author's stated position (2.9.1) is that witness from being and faith through hearing are complementary; recorded as history in App E E.14.",
        "- **Darkness rest vs physical description** — the 2.9 verdict applied to a reading the author did not propose; the hypothesis is unresolved, not rejected (Ch 17 concept 5; App E E.14).",
        "- **Darkness and receiver conditions** — a receiver's threshold belongs to how physical darkness is encountered, not to the ontology of darkness; the exact manifestation relation remains open (2.9.5).",
        "- **Alethinos** — John 1:9's contrast is with John the Baptist; the discriminator is narrowed (Ch 17).",
        "- **Ch 14 moral darkness** — kept as the book's interpretation beside the seven distinctions; it does not make created darkness evil (Ch 14 note).",
        "- **Ch 1 opening order** — the old 'real condition' reading is superseded; Chapter 1 states the positive ontology briefly and routes the developed argument to Chapter 17 (2.9.5).",
        "- **#31 input defects** — six reconciliation amendments (`meta/iomr-inputs/rs/cbo29-living-view-amendments.json`), unchanged in 2.9.1; one is an inferred `specifies` link awaiting author review.",
        "- **Superseded** — Slice 1 wording of the RS primary intent, outcome and process model (superseded by #27; history only). The 2.9.1 revisions are `update_record` patches: SCL keeps each record's previous digest and provenance.",
        "- **Relationships the book does not state** — listed above. The model may claim too much, or the book too little. That is the author's to decide, and no sentence was added to make the count complete. One was added to Ch 16 §5, where the dependence of corroboration on encounter was plain from the argument.",
        "- **'Spiritual and moral order'** — retired as an umbrella in 2.9.2 (App E E.15). `proposition-cbo-e-061` is restated for God's being and the purpose grounded in him.",
        "", "## Summary", "",
        f"- Records: {len(recs)} ({len(canon)} canonical, {len(ops)} candidate). Every one has a recorded place or disposition: {counts['printed']} content records and {counts['process']} process or governance records.",
        f"- Of the {counts['printed']} content records, {counts['N']} are located in a chapter or the glossary and {counts['printed'] - counts['N']} in Appendix E alone; {counts['S']} have been semantically checked.",
        f"- Relationships between propositions: {len(content_rels)}; {verdicts.count('stated')} stated in the book, {verdicts.count('**not stated**')} not stated, {verdicts.count('not checked')} not checked.",
        f"- Questions: {sum(1 for x in inv if x['op']=='add_question')}. Relationships in all: {len(rels)}.",
        f"- Unmapped: {len(missing)}."]
levels = ["## What this register shows, and what it does not", "",
          "| Level | Meaning | Count |", "| --- | --- | --- |",
          f"| Inventoried | Has a place or a stated disposition | {len(recs)} of {len(recs)} records |",
          f"| Narratively developed | The place is in a chapter or the glossary, not in Appendix E alone | {counts['N']} of {counts['printed']} content records |",
          f"| Semantically checked | Words chosen as carrying the meaning are present there | {counts['S']} of {counts['printed']} content records |",
          f"| Relationship checked | The book was read for whether it states the relationship, in its direction | {len(content_rels) - verdicts.count('not checked')} of {len(content_rels)} between propositions |", "",
          "None of these shows the next. An inventory is not an explanation. A phrase that is present shows that a stated meaning has not been lost; it does not show that the passage is right or that the whole record is represented. The phrases were chosen by an assistant and not by the author."]
at = out.index("@@LEVELS@@")
out[at:at + 1] = levels
target = Path(__file__).parent / "v2.9.2-model-to-manuscript-register.md"
text = "\n".join(out) + "\n"
stale = "--check" in sys.argv[1:] and (not target.exists() or target.read_text() != text)
if "--check" not in sys.argv[1:]:
    target.write_text(text)
print("\n".join(out[-6:]))
problems = {"UNMAPPED": missing, "PHRASES": fidelity_fail, "RELATIONS": relation_fail + [f"not in the model: {a}" for a in absent], "STATUS": status_fail}
for name, found in problems.items():
    if found:
        print(name, *found, sep="\n  ")
if stale:
    print("out of date: run build_v292_register.py")
sys.exit(1 if stale or any(problems.values()) else 0)
