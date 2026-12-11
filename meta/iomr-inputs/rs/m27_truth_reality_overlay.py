"""Build a candidate review input: the Slice 1 assembled input plus the 10 Dec author clarification (RS #27).

    python m27_truth_reality_overlay.py SLICE1_INPUT_JSON OUT_JSON

The Slice 1 input (443 operations at 97fe478) is not modified; the candidate is written separately.
All new wording is attributed to the draft clarification and remains pending author review.
"""
import copy
import json
import sys

SRC = "author-truth-reality-20261210"
DOC = "meta/iomr-inputs/rs/author-truth-reality-clarification-2026-12-10.md"
CITE = SRC + ":" + DOC
PENDING = "Assistant formulation of the 10 December author clarification (RS #27 draft); pending author review, not adopted."

base = json.load(open(sys.argv[1]))
changes = copy.deepcopy(base["changes"])
by_id = {c["record"]["id"]: c["record"] for c in changes if c["op"] == "add_record"}


def reword(record_id, description, anchor):
    record = by_id[record_id]
    record["description"] = description
    record["metadata"].setdefault("evidence", []).append(f"{CITE}#{anchor}")
    record["metadata"]["inference"] = PENDING + " Earlier wording is preserved in the 97fe478 input."


reword("intent-rs-coherence-inquiry",
       "The continual pursuit of truth, focused on reality as accessible to creaturely beings. Truth governs the purpose; "
       "coherence governs the pursuit (see the process model). The Relational Substrate hypothesis serves the inquiry, "
       "not the reverse; the book and research are realisations of it.",
       "Primary intent (proposed refined wording)")
reword("outcome-rs-coherence-inquiry",
       "Increasingly accurate, coherent, substantively constrained, integrated and defensible understanding of accessible "
       "reality: a growing ability to state what must follow from declared commitments and what would have to change when "
       "substantive new coherence factors are encountered. Not possession of exhaustive truth or a guaranteed trajectory; "
       "the journey and isolated metrics are not themselves the value.",
       "Further outcome review — maturation of understanding")
reword("model-rs-coherence-inquiry",
       "Governing methodology: wholehearted commitment to, application of and continual refinement of an evolving system "
       "of coherence constraints, without entrenchment. Seek substantive coherence factors, identify their grounds, "
       "applicability and constraining effect, challenge adopted and rival accounts symmetrically, integrate or resolve "
       "dissonance where warranted while preserving unresolved dissonance and reopening conditions, and keep worked "
       "reasoning traceable. A practice, not a mandatory linear workflow; coherence does not by itself establish truth.",
       "Process Model — governing methodology")

new = [{"op": "declare_source", "source": {"alias": SRC, "path": DOC, "ref": "8a884998"}}]


def proposition(key, statement, kind, anchor):
    new.append({"op": "add_record", "foundation_change": True, "record": {
        "id": f"proposition-rs-{key}", "type": "Proposition", "name": f"RS {key.replace('-', ' ')}",
        "description": statement, "status": "proposed",
        "metadata": {"basis": "inferred", "inference": PENDING, "evidence": [f"{CITE}#{anchor}"],
                     "authority": {"kind": "foundation", "context": "foundation-relational-substrate"},
                     "epistemic": {"statement_type": kind, "adoption": "provisional",
                                   "applicability": "Within the RS inquiry; contextual meaning, not a universal definition.",
                                   "attribution": [f"{CITE}#{anchor}"],
                                   "warrants": [{"kind": "unresolved", "grounds": [],
                                                 "rationale": "Author-confirmed draft direction; independent grounds not mapped."}]}}}})


D = "Contextual semantic distinctions"
proposition("truth-totality", "Truth is the totality of what is true, including what is inaccessible to creaturely beings.", "definition", D)
proposition("reality-accessible", "Reality, in this inquiry, is that domain of truth creaturely beings can encounter in some way, including experience, awareness and revelation; not merely what is currently known or measurable.", "definition", D)
proposition("understanding-incomplete", "Understanding is our evolving and incomplete grasp of accessible reality.", "definition", D)
proposition("coherence-discipline", "Coherence is the governing discipline by which understanding is pursued and refined, not an independent guarantee of truth.", "definition", D)
proposition("accessible-inaccessible-premise", "There are aspects of truth accessible to creaturely beings and aspects beyond their capacity to encounter; currently inaccessible differs from intrinsically inaccessible, and neither domain's inventory is inferred.", "premise", "Explicit foundational metaphysical premise")

candidate = {"title": base.get("title", "Slice 1") + " + 10 Dec truth/reality clarification (candidate)", "changes": changes + new}
json.dump(candidate, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
print(len(base["changes"]), "->", len(candidate["changes"]))
