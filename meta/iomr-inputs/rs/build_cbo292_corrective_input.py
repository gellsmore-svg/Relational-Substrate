"""Build the CBO 2.9.2 candidate model corrections from the accepted whole-book review.

Writes ``cbo292-corrective-candidate-input.json``: changes applied after the 2.9.1 living view. The
umbrella "spiritual and moral order" is replaced by five distinguished senses, the records that used
it are revised in place (SCL keeps each earlier digest and provenance), and the one-edition decision is
carried into the records that assumed derived editions. Nothing here approves anything.
Run: ``python3 build_cbo292_corrective_input.py`` (no arguments).
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALIAS = "cbo-comprehensive-review-20261219"
PATH = "books/v2/analysis/v2.9.1-comprehensive-review-findings.md"
SOURCE_REF = "450ca0652124b4f2a4d8f2836a3a0269664c766a"
F1 = "F1 — Disambiguate the spiritual and moral order"
F3 = "F3 — State model coverage and semantic verification precisely"
F5 = "F5 — Retire the tiered editions and maintain one authoritative book"
INFERENCE = ("Assistant-articulated record of a finding in the accepted whole-book review of 19 December 2026 "
             "(CBO 2.9.2); no authenticated semantic adoption.")
THEO = "RS/CBO candidate within the scoped theological inquiry; no automatic admission as a coherence factor."

earlier = {}
for name in ("cbo291-author-refinement-candidate-input.json",):
    for change in json.loads((HERE / name).read_text())["changes"]:
        record = change.get("record") or {"id": change.get("id"), **(change.get("patch") or {})}
        if record.get("metadata"):
            earlier[record["id"]] = record["metadata"]


def cite(anchor):
    return f"{ALIAS}:{PATH}#{anchor}"


def epistemic(kind, role, rationale, applicability, attribution, warrant="unresolved"):
    return {"statement_type": kind, "adoption": "provisional",
            "warrants": [{"kind": warrant, "grounds": [], "rationale": rationale}],
            "roles": [role], "attribution": attribution, "applicability": applicability}


def new(rid, name, description, kind, role, rationale, anchor=F1):
    return {"op": "add_record", "record": {
        "id": rid, "type": "Proposition", "name": name, "description": description, "status": "proposed",
        "metadata": {"basis": "inferred", "inference": INFERENCE, "evidence": [cite(anchor)],
                     "epistemic": epistemic(kind, role, rationale, THEO, [cite(anchor)])}}}


def reword(rid, description, name=None):
    """Change the wording of a 2.9.1 record; its evidence and standing are kept beside the new source."""
    old = earlier[rid]
    ep = {**old["epistemic"], "attribution": old["epistemic"]["attribution"] + [cite(F1)]}
    metadata = {**old, "evidence": old["evidence"] + [cite(F1)], "epistemic": ep}
    return {"op": "update_record", "id": rid, "patch": {"description": description, "metadata": metadata,
                                                        **({"name": name} if name else {})}}


def link(source, target, rationale):
    return {"op": "add_relationship", "relationship": {
        "id": f"{source}-depends_on-{target}", "type": "depends_on", "from": source, "to": target, "rationale": rationale}}


def question(text, context, blocks):
    return {"op": "add_question", "question": {
        "Question": text, "Context": context, "Raised by": "Whole-book review (CBO 2.9.2)", "Date raised": "2026-12-20",
        "Status": "open", "Risk Level": "Medium", "Owner": "Book author", "Blocks": blocks, "Resolution": "unresolved",
        "Evidence": cite(F1)}}


SENSES, HEAVEN = "proposition-rs-spiritual-senses", "proposition-rs-heaven-created"
changes = [
    {"op": "declare_source", "source": {"alias": ALIAS, "path": PATH, "ref": SOURCE_REF}},
    new(SENSES, "Five senses of 'spiritual' distinguished",
        "Five referents are kept apart: (1) God's own being, uncreated; (2) moral truth and purpose, grounded in God, "
        "neither a creature nor a realm beside him; (3) the heavenly realm, created; (4) spiritual creatures and human "
        "persons, soul as well as body, created; (5) God's own work in persons, as in regeneration, which is his act in a "
        "creature and not a process of the substrate. No statement about one is extended to another.",
        "definition", "cbo:working-definition",
        "The umbrella 'spiritual and moral order' placed created heaven, spiritual creatures and souls outside creation on "
        "the natural reading of some sentences."),
    new(HEAVEN, "Heaven, spiritual creatures and human souls are created",
        "The heavenly realm and its hosts, spiritual creatures and human souls are created (Nehemiah 9:6; Colossians 1:16). "
        "The Creator-creature distinction is absolute. When the heavenly realm was created, and how that stands to the three "
        "creative acts of Genesis 1, is open; Hebrews 9:11 ('not of this building') is read as not of the present physical "
        "creation, which the verse does not say in as many words.",
        "premise", "cbo:theological-constraint",
        "Explicit for heaven and its host in Nehemiah 9:6 and for things in heaven, visible and invisible, in Colossians 1:16."),
    {"op": "update_record", "id": "proposition-cbo-e-061", "patch": {
        "name": "cbo-e-061 God is prior in being, and purpose grounded in him is prior, to the material creation",
        "description": "God is prior in being, and the moral truth and purpose grounded in him are prior in purpose, to the "
                       "material creation; the created runtime order depends on God and, by design, shows something of him "
                       "and of his purpose"}},
    reword("proposition-rs-heavenly-referents",
           "Distinguish the visible heavens; the created physical cosmos; the non-manifest foundation of physical creation "
           "(created, not spiritual); heavenly things, including the created heavenly realm and its hosts; the third heaven "
           "(2 Cor 12:2-4); and God's own nature and presence. Not every biblical occurrence of 'heaven' denotes the same "
           "referent. The invisible substrate is never identified with heaven, with a spiritual creature or with God, and God "
           "is not ontologically confined to any location (1 Kings 8:27)."),
    reword("proposition-rs-manifestation-interface",
           "Concept 7 of seven: a candidate interface between the manifest and non-manifest aspects of created physical "
           "reality. Conceptual; no two-substance architecture, scale or physical access mechanism is established. "
           "'Non-manifest' must always say which it means: the created non-manifest foundation of physical order is not God, "
           "not heaven and not a spiritual creature."),
    {"op": "update_record", "id": "requirement-cbo-pinned-input", "patch": {
        "name": "Pin the edition to its source",
        "description": "The CBO revision workflow SHALL identify the manuscript commit and revision and SHALL distinguish "
                       "authored chapters from generated outputs. One edition is maintained: the full second edition, assembled "
                       "from books/v2/manuscript. A retired edition SHALL NOT be presented as current."}},
    {"op": "update_record", "id": "requirement-cbo-sync", "patch": {
        "description": "The CBO revision workflow SHALL verify Appendix E, glossary, sources, concept graph and the generated "
                       "outputs of the one maintained edition against affected manuscript claims before release."}},
    {"op": "update_record", "id": "requirement-cbo-living-model-coverage", "patch": {
        "name": "Account for the living model in the book, and say how far the account has been checked"}},
    link("proposition-cbo-e-061", SENSES, "Priority is claimed for the first two senses only."),
    link("proposition-rs-heavenly-referents", SENSES, "The created heavenly realm is one of the five senses and one of the six referents."),
    link("proposition-rs-representation-direction", SENSES, "A proposed representation must say which of the five it represents."),
    link(HEAVEN, SENSES, "States which of the five senses are created."),
    question("When was the heavenly realm created, and how does its creation stand to the three creative acts of Genesis 1?",
             "Genesis 1:1 names the heaven and the earth. The three acts are read as introducing physical existence, animate "
             "agency and human persons.", HEAVEN),
    question("Does 'not of this building' in Hebrews 9:11 mean not of the present physical creation, or not created?",
             "The book adopts the first. It bears on the third heaven and on 'heaven itself' in Hebrews 9:24.", HEAVEN),
]
out = HERE / "cbo292-corrective-candidate-input.json"
out.write_text(json.dumps({"title": "CBO 2.9.2 corrections after the whole-book review", "changes": changes}, indent=2, ensure_ascii=False) + "\n")
print(len(changes), "operations")
