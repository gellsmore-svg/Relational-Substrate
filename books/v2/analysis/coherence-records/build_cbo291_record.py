"""Build the coherence record for the CBO 2.9.1 author-directed refinement (coherence skill schema).

Writes cbo291-author-refinement.json beside this script. Check it with
``python3 ~/.claude/skills/coherence/scripts/coherence_check.py validate cbo291-author-refinement.json``.
Scripture evidence is KJV, retrieved from Project Gutenberg eBook #10; the prose account with every
relied-upon passage quoted in full is ../v2.9.1-coherence-reassessment.md.
"""
import json
from pathlib import Path


def s(v, why, conf="med"):
    return {"score": v, "why": why, "conf": conf}


WHY = {"RR": {0: "no meaningful split", 1: "no meaningful split found under three lenses", 2: "one possible split, judged not to change assessment", 3: "contains separable subclaims", 4: "several separable subclaims", 5: "bundle"},
       "CP": {0: "single claim", 1: "single claim with scope qualifier", 2: "two linked elements", 3: "several linked elements", 4: "many elements", 5: "bundle"},
       "SA": {0: "terms fixed", 1: "terms stable in context", 2: "one term needs scoping", 3: "key term ambiguous across levels", 4: "several ambiguous terms", 5: "meaning unclear"},
       "AB": {0: "no added assumption", 1: "minor assumption recorded", 2: "assumption recorded and modest", 3: "rests on listed premises", 4: "rests on unverified premises", 5: "assumption-driven"},
       "UD": {0: "no open dependency", 1: "minor open dependency", 2: "some open dependency", 3: "depends on unresolved research", 4: "depends on several unresolved items", 5: "dependency unknown"}}
CW = {"C": "consistency with book and text", "P": "stability of meaning and scope", "A": "anchoring in text, Ed or physics",
      "R": "coverage actually earned", "D": "ability to separate rivals", "U": "open assumptions and bridges"}


def red(*v):
    return {k: s(x, WHY[k][x]) for k, x in zip(["RR", "CP", "SA", "AB", "UD"], v)}


def coh(*v):
    return {"local": {k: s(x, CW[k] + " (see v2.9.1-coherence-reassessment.md)") for k, x in zip("CPARDU", v)}}


LENS = ["hidden_compound", "missing_assumption", "quantifier_scope"]


def prim(rr=1):
    return [{"round": i + 1, "lens": LENS[i], "RR": rr, "note": n}
            for i, n in enumerate(["no independently variable subclaim found", "assumptions recorded", "scope words carried"])]


units, ev, rel = [], [], []


def U(id, orig, ana, typ, origin, status, r, c, parent=None, hist=None, assum=None, extra=None):
    u = {"id": id, "original": orig, "analytical": ana, "type": typ, "origin": origin, "status": status,
         "reducibility": r, "coherence": c, "history": hist or [], "open_splits": [], "assumptions": assum or []}
    if parent:
        u["parent"] = parent
    if extra:
        u.update(extra)
    units.append(u)


def E(id, kind, prov, cit, grp, summ):
    ev.append({"id": id, "kind": kind, "provenance": prov, "citation": cit, "source_group": grp, "summary": summ})


def R(id, typ, frm, to, val, note, joint=False, between=None):
    r = {"id": id, "type": typ, "from": frm, "to": to, "joint": joint, "validity": val, "note": note}
    if between:
        r["between"] = between
    rel.append(r)


REVISED = {"round": 1, "lens": "missing_assumption", "RR": 2,
           "note": "2.9 verdict revisited after the author's reconstruction (structure corrected, not new evidence)"}

# ---- Evidence (KJV retrieved) -----------------------------------------------------------------
E("E1", "observation", "retrieved", "1 Peter 3:1-2 (KJV): ...that, if any obey not the word, they also may without the word be won by the conversation of the wives; While they behold your chaste conversation coupled with fear.", "S-1pet3", "Witness consequential without the word.")
E("E2", "observation", "retrieved", "2 Corinthians 4:10-11 (KJV): ...that the life also of Jesus might be made manifest in our body... that the life also of Jesus might be made manifest in our mortal flesh.", "S-2cor4", "Embodied manifestation of the life of Jesus.")
E("E3", "observation", "retrieved", "2 Corinthians 4:2 (KJV): ...by manifestation of the truth commending ourselves to every man's conscience in the sight of God.", "S-2cor4", "Conscience as receiver of manifested truth (same source group as E2).")
E("E4", "observation", "retrieved", "Romans 10:17 (KJV): So then faith cometh by hearing, and hearing by the word of God.", "S-rom10", "Faith's stated route is hearing the word.")
E("E5", "observation", "retrieved", "1 Corinthians 3:6-7 (KJV): I have planted, Apollos watered; but God gave the increase...", "S-1cor3", "Regeneration and growth are God's.")
E("E6", "observation", "retrieved", "John 3:19-21 (KJV): ...every one that doeth evil hateth the light... lest his deeds should be reproved.", "S-john3", "Recognition can lead to refusal.")
E("E7", "empirical", "retrieved", "Ed or-hoshekh (b19470b): hoshekh 'obscurity, where there is too little light to see by'; darkness divided, named, bounded and created (Isa 45:7); 'substance' and 'mere lack' both overreach.", "S-ed", "Lexical: optical sense ordinary; text goes beyond mere lack.")
E("E8", "empirical", "recalled", "Physics: regions without visible light retain fields, gravitation, matter in motion; 'darkness' is band- and receiver-relative (a region dark in the visible may be bright in infrared).", "S-physics", "Physical activity persists in the dark; darkness is relative to a receiver's band.")
E("E9", "observation", "retrieved", "Exodus 33:20-23 (KJV): Thou canst not see my face: for there shall no man see me, and live... I will put thee in a clift of the rock, and will cover thee with my hand while I pass by...", "S-ex33", "God deliberately limits manifestation of his glory for a creature's sake.")
E("E10", "observation", "retrieved", "Exodus 34:29-35 (KJV) with 2 Corinthians 3:13: Moses put a vail on his face... that the children of Israel could not stedfastly look...", "S-veil", "Attenuation of reflected glory for those unable to bear it.")
E("E11", "observation", "retrieved", "1 Timothy 6:16 (KJV): ...dwelling in the light which no man can approach unto; whom no man hath seen, nor can see...", "S-1tim6", "God's own dwelling described as unapproachable light.")
E("E12", "observation", "retrieved", "Psalm 18:11; Exodus 20:21; 1 Kings 8:12 (KJV): darkness his secret place; the thick darkness where God was; dwell in the thick darkness.", "S-covering", "Darkness as divine covering, with God present.")
E("E13", "observation", "retrieved", "1 John 1:5 (KJV): ...God is light, and in him is no darkness at all.", "S-1john1", "No darkness in God.")
E("E14", "observation", "retrieved", "1 Samuel 17:37 (KJV): The LORD that delivered me out of the paw of the lion... he will deliver me out of the hand of this Philistine.", "S-1sam17", "Explicit reasoning from past deliverance to present trust.")
E("E15", "observation", "retrieved", "2 Corinthians 1:8-10 (KJV): ...Who delivered us from so great a death, and doth deliver: in whom we trust that he will yet deliver us.", "S-2cor1", "Past, present and future deliverance consolidate trust.")
E("E16", "observation", "retrieved", "Philippians 4:11-13 (KJV): ...I have learned, in whatsoever state I am, therewith to be content... I can do all things through Christ which strengtheneth me.", "S-phil4", "Learned capacity across a widening range of states.")
E("E17", "observation", "retrieved", "2 Timothy 2:3 (KJV): Thou therefore endure hardness, as a good soldier of Jesus Christ.", "S-2tim2", "Endurance as formed, soldierly capacity.")
E("E18", "observation", "retrieved", "Hebrews 12:10-11 (KJV): ...for our profit, that we might be partakers of his holiness... unto them which are exercised thereby.", "S-heb12", "Chastening changes the receiver; conditional on exercise.")
E("E19", "observation", "retrieved", "James 1:17; Romans 6:23 (KJV): Every good gift... is from above; the gift of God is eternal life.", "S-gift", "Gifts remain gifts.")
E("E20", "observation", "retrieved", "2 Corinthians 12:2-4 (KJV): ...caught up to the third heaven... caught up into paradise, and heard unspeakable words...", "S-2cor12", "Third heaven, also called paradise.")
E("E21", "observation", "retrieved", "Deuteronomy 10:14; 1 Kings 8:27 (KJV): the heaven and the heaven of heavens is the LORD's; the heaven and heaven of heavens cannot contain thee.", "S-heavens", "Plural heavens; God not contained.")
E("E22", "observation", "retrieved", "Hebrews 9:23-24 (KJV): ...patterns of things in the heavens... the figures of the true; but into heaven itself, now to appear in the presence of God for us.", "S-heb9", "Heavenly originals; heaven itself as God's presence.")
E("E23", "observation", "retrieved", "John 6:32 (KJV): Moses gave you not that bread from heaven; but my Father giveth you the true bread from heaven.", "S-john6", "'True' marks the heavenly original over the earthly provision.")
E("E24", "observation", "retrieved", "John 1:8-9 (KJV): He was not that Light, but was sent to bear witness of that Light. That was the true Light...", "S-john1", "'True Light' contrasted with John the Baptist, not with created light.")
E("E25", "observation", "retrieved", "1 Thessalonians 1:9 (KJV): ...turned to God from idols to serve the living and true God.", "S-1thess1", "'True' as genuine against false; no priority of being implied.")
E("E26", "observation", "retrieved", "Ephesians 5:31-32 (KJV): ...they two shall be one flesh. This is a great mystery: but I speak concerning Christ and the church.", "S-eph5", "A created institution read by Scripture as corresponding to Christ and the church.")
E("E27", "observation", "retrieved", "2 Corinthians 4:6 (KJV): For God, who commanded the light to shine out of darkness, hath shined in our hearts...", "S-2cor4", "Explicit correspondence; the kind of correspondence not stated.")

# ---- Units -----------------------------------------------------------------------------------
U("V0", "CBO 2.9.1 refinement", "Five refined clusters: witness (W), darkness (D), covering (C), hope (H), heavenly referents and representation (P)",
  "conclusion", "supplied", "decomposed", red(4, 5, 3, 3, 4), coh(4, 3, 3, 4, 3, 4), assum=["B1p"],
  extra={"reconstruction_check": {"ok": True, "note": "W+D+C+H+P recover sections 1-6 of the author's direction; section 7 precision items are carried in the prose record"}})

U("W", "Ontological foundation of witness", "Witness from transformed being, its processes and relation to proclamation", "conclusion", "supplied", "decomposed",
  red(3, 4, 2, 3, 3), coh(4, 3, 4, 4, 3, 2), parent="V0", assum=["B1p"],
  extra={"reconstruction_check": {"ok": True, "note": "W1-W7 are the author's seven distinctions; W8 is the principle"}})
U("W1", "Ontological transformation", "God transforms a person toward conformity to Christ", "claim", "supplied", "primitive", red(1, 1, 1, 1, 0), coh(5, 4, 5, 3, 3, 0), parent="W", hist=prim())
U("W2", "Embodied manifestation", "The life of Jesus is made manifest in mortal flesh", "observation", "retrieved", "primitive", red(1, 1, 1, 0, 0), coh(5, 4, 5, 3, 3, 0), parent="W", hist=prim())
U("W3", "Relational encounter", "Another person meets that manifestation in ordinary relation", "claim", "supplied", "primitive", red(1, 1, 1, 1, 0), coh(5, 4, 4, 2, 2, 0), parent="W", hist=prim())
U("W4", "Ontological recognition", "The other may recognise truth, beauty and ontological correctness through retained created constitution", "hypothesis", "supplied", "unresolved",
  red(2, 2, 2, 3, 2), coh(4, 3, 3, 4, 2, 2), parent="W", assum=["conscience as receiver (E3)", "image retained after the Fall"])
U("W5", "Verbal proclamation", "The gospel is spoken", "claim", "supplied", "primitive", red(1, 0, 1, 0, 0), coh(5, 5, 5, 2, 3, 0), parent="W", hist=prim())
U("W6", "Faith through hearing", "Faith comes by hearing the word of God", "observation", "retrieved", "primitive", red(1, 1, 1, 0, 0), coh(5, 5, 5, 3, 3, 0), parent="W", hist=prim())
U("W7", "Regeneration by God", "Spiritual regeneration is by divine agency alone", "claim", "supplied", "primitive", red(1, 1, 1, 0, 0), coh(5, 5, 5, 3, 3, 0), parent="W", hist=prim())
U("W8", "Witness from being is substantive", "Manifestation of Christ's life is itself a substantive ontological witness, potentially consequential through encounter and recognition before proclamation; it also grounds proclamation's credibility; it is not a route of faith or regeneration",
  "claim", "supplied", "unresolved", red(2, 3, 2, 2, 2), coh(5, 4, 4, 4, 3, 2), parent="W", assum=["W4 recognition"],
  hist=[REVISED, {"round": 2, "lens": "hidden_compound", "RR": 2, "note": "2.9 read 'foundation' as a claim about how faith arises; split into W1-W7 removes that reading"}])
U("D", "Darkness: seven concepts", "Seven independently identifiable concepts, not mutually exclusive, not conflated", "conclusion", "supplied", "decomposed",
  red(4, 5, 4, 3, 4), coh(4, 4, 3, 3, 2, 4), parent="V0", assum=["B1p"],
  extra={"reconstruction_check": {"ok": True, "note": "D1-D7 are the author's seven concepts; M1 is the methodological principle"}})
U("D1", "Optical absence", "Absence or insufficiency of illumination", "observation", "retrieved", "primitive", red(1, 0, 1, 0, 0), coh(5, 4, 5, 3, 2, 0), parent="D", hist=prim())
U("D2", "Definite condition of created order", "A real, nameable, bounded condition of the manifest created world", "interpretation", "supplied", "unresolved", red(2, 2, 2, 2, 2), coh(4, 3, 3, 3, 2, 2), parent="D")
U("D3", "Underlying non-manifest relational state", "Physical darkness may correspond to a particular relational state on the non-manifest side of the interface, of which darkness is the manifestation", "hypothesis", "supplied", "unresolved",
  red(2, 2, 3, 3, 4), coh(4, 2, 2, 4, 1, 4), parent="D", assum=["D7 interface", "receiver for which darkness is defined (E8)"],
  hist=[REVISED, {"round": 2, "lens": "quantifier_scope", "RR": 2, "note": "2.9 mapped D3 onto D2; restored as a distinct unit"}])
U("D4", "Possible entity", "Darkness as an ontological entity", "hypothesis", "supplied", "unresolved", red(2, 2, 3, 4, 3), coh(3, 2, 1, 2, 1, 4), parent="D", assum=["entity-like grammar might indicate an entity (Ed: does not entail)", "if an entity, created (Isa 45:7)"])
U("D5", "Rest as characteristic or mechanism of D3", "The underlying state of D3 may be characterised by rest or inactivity; not that dark regions lack physical activity", "hypothesis", "supplied", "unresolved",
  red(2, 2, 3, 4, 4), coh(4, 2, 1, 3, 1, 5), parent="D", assum=["D3", "D7"],
  hist=[REVISED, {"round": 2, "lens": "hidden_compound", "RR": 2, "note": "2.9 tested 'dark regions are inactive', a form the author did not propose; that verdict does not apply to D5"}])
U("D5x", "Dark regions are physically inactive", "Generated rival reading (the 2.9 'strong form'): wherever it is dark, physical activity ceases", "hypothesis", "generated", "unresolved",
  red(1, 1, 1, 1, 0), coh(1, 4, 1, 1, 3, 0), parent="D", extra={"gap": "Misreconstruction recorded for history", "decision": "rejected"})
U("D6", "Cross-category non-manifestation", "Non-manifestation as a possible recurring structure across categories; not necessarily at every level", "hypothesis", "supplied", "unresolved", red(2, 2, 3, 2, 3), coh(4, 3, 3, 4, 2, 3), parent="D")
U("D7", "Manifestation interface", "Interface between manifest and non-manifest aspects of created physical reality", "hypothesis", "supplied", "unresolved", red(2, 2, 3, 3, 3), coh(4, 3, 2, 3, 1, 3), parent="D", assum=["Heb 11:3 read ontologically", "a created non-manifest foundation exists (RS hypothesis)"])
U("M1", "Equivalence and access distinguished", "Observational, ontological and mechanistic equivalence, discrimination and direct access are distinct; absence of direct discrimination justifies neither adoption nor rejection", "claim", "supplied", "primitive",
  red(1, 1, 1, 1, 1), coh(5, 4, 4, 4, 3, 1), parent="D", hist=prim())
U("C", "Divine covering", "Darkness around God reconsidered; attenuation hypothesis", "conclusion", "supplied", "decomposed", red(3, 3, 3, 3, 3), coh(4, 3, 3, 4, 2, 3), parent="V0", assum=["B1p"],
  extra={"reconstruction_check": {"ok": True, "note": "C1-C3 corrections and C4 hypothesis recover section 4"}})
U("C1", "Presence does not exclude physical absence of light", "God's presence within darkness is compatible with physical absence of illumination", "claim", "inferred", "primitive", red(1, 1, 1, 0, 0), coh(5, 5, 4, 2, 3, 0), parent="C", hist=prim())
U("C2", "Around is not in", "Darkness around God and no darkness in God differ by relation (location/covering versus constitution) before any difference of category or sense", "claim", "inferred", "primitive", red(1, 1, 1, 0, 0), coh(5, 5, 4, 3, 3, 0), parent="C", hist=prim())
U("C3", "Limitation of manifestation is textual", "Scripture explicitly describes God limiting the manifestation of his glory for creatures' sake", "observation", "retrieved", "primitive", red(1, 1, 1, 0, 0), coh(5, 4, 5, 3, 3, 0), parent="C", hist=prim())
U("C4", "Covering as attenuation", "The darkness of divine covering may be an attenuation, withholding or limitation of manifested glory to creaturely perception, perhaps extreme; never a diminution of intrinsic glory", "hypothesis", "supplied", "unresolved",
  red(2, 2, 2, 3, 3), coh(5, 3, 3, 4, 3, 3), parent="C", assum=["darkness of Ps 18:11 belongs to the pattern of C3 (inference)"])
U("H", "Growth and consolidation of hope", "Extension of the Romans 5 inquiry", "conclusion", "supplied", "decomposed", red(3, 4, 2, 3, 3), coh(4, 3, 4, 4, 2, 3), parent="V0", assum=["B1p"],
  extra={"reconstruction_check": {"ok": True, "note": "H1-H4 recover sections 5.1-5.4"}})
U("H1", "Consolidation of hope", "Recurrence of comparable pressures, met again after enduring them in faith, may strengthen and substantiate hope", "hypothesis", "supplied", "unresolved", red(2, 2, 2, 2, 2), coh(5, 3, 4, 3, 2, 2), parent="H")
U("H2", "Expansion of hope", "Transformative experience may extend the range of circumstances a person can face in faith", "hypothesis", "supplied", "unresolved", red(2, 2, 2, 2, 2), coh(5, 3, 3, 3, 2, 2), parent="H")
U("H3", "Capacity to receive", "Ontological growth may increase capacity to receive, appreciate and faithfully respond to God's blessings", "hypothesis", "supplied", "unresolved", red(2, 2, 3, 2, 2), coh(4, 3, 3, 3, 2, 2), parent="H")
U("H4", "Boundaries", "Not earning; suffering not intrinsically good or universally necessary; growth distinct from fulfilment; God's love the ground", "claim", "supplied", "primitive", red(1, 2, 1, 0, 0), coh(5, 4, 5, 3, 3, 0), parent="H", hist=prim())
U("P", "Heavenly referent and representation", "Referents of heaven; third heaven; alethinos; programme", "conclusion", "supplied", "decomposed", red(3, 4, 3, 3, 3), coh(4, 3, 3, 4, 2, 3), parent="V0", assum=["B1p"],
  extra={"reconstruction_check": {"ok": True, "note": "P1-P4 recover section 6"}})
U("P1", "Heavenly referents differ", "Not every 'heaven' denotes the same referent; substrate is not heaven; God is not confined", "claim", "supplied", "primitive", red(1, 2, 1, 0, 1), coh(5, 4, 5, 3, 4, 1), parent="P", hist=prim())
U("P2", "Third heaven as God's dwelling", "2 Cor 12:2-4's third heaven (paradise) refers to God's heavenly dwelling", "interpretation", "supplied", "unresolved", red(2, 1, 2, 2, 2), coh(4, 3, 3, 3, 2, 2), parent="P")
U("P3", "Alethinos marks priority", "Where Scripture calls a reality 'true' it marks the heavenly original of an earthly figure", "hypothesis", "supplied", "unresolved", red(2, 2, 3, 2, 3), coh(3, 2, 3, 3, 3, 3), parent="P",
  hist=[{"round": 1, "lens": "quantifier_scope", "RR": 2, "note": "new evidence: John 1:8-9 contrast is with John the Baptist; 1 Thess 1:9 is genuine-versus-false"}])
U("P4", "Designed representation as programme", "Particular material realities may have been constituted to represent particular heavenly realities, case by case", "hypothesis", "supplied", "unresolved", red(2, 2, 2, 3, 3), coh(4, 3, 3, 4, 2, 3), parent="P", assum=["E.10 general representation premise", "design discernible case by case from Scripture"])

# ---- Relations --------------------------------------------------------------------------------
R("R1", "evidence_for", ["E2"], "W2", "valid", "Direct reading")
R("R2", "evidence_for", ["E1"], "W8", "valid", "Won 'without the word' by what is beheld: witness consequential before or apart from proclamation")
R("R3", "evidence_for", ["E3"], "W4", "questionable", "Conscience as receiver of manifested truth; mechanism unshown")
R("R4", "infers", ["W2", "W3", "W4"], "W8", "valid", "Manifestation met in encounter and recognised: substantive and potentially consequential, conditional on W4", joint=True)
R("R5", "qualifies", ["W6"], "W8", "valid", "Complementary, not contradictory: W8 makes no claim that faith arises without hearing; 2.9's dissonance rested on reading W8 as such a claim")
R("R6", "qualifies", ["E6"], "W4", "valid", "Recognition can lead to refusal; recognition is not acceptance")
R("R7", "evidence_for", ["E5"], "W7", "valid", "God gives the increase")
R("R8", "evidence_for", ["E4"], "W6", "valid", "Direct reading")
R("R9", "evidence_for", ["E7"], "D1", "valid", "Ordinary sense")
R("R10", "evidence_for", ["E7"], "D2", "valid", "Named, divided, bounded, created")
R("R11", "contradicts", ["E8"], "D5x", "valid", "Dark regions are physically active")
R("R12", "qualifies", ["E8"], "D3", "valid", "Not contradicted; but darkness is receiver- and band-relative, so D3 must say for which receiver darkness is its manifestation")
R("R13", "depends_on", ["D3"], "D7", "valid", "State on the non-manifest side presupposes the interface")
R("R14", "depends_on", ["D5"], "D3", "valid", "Rest is a candidate characteristic of D3")
R("R15", "qualifies", ["M1"], "D3", "valid", "Observational equivalence with D1 would not settle D3 either way")
R("R16", "distinguishes", ["E8"], "D5x", "valid", "Separates the author's hypothesis from the rejected reading", between=["D5", "D5x"])
R("R17", "evidence_for", ["E12"], "D6", "valid", "Covering with God present fits non-manifestation")
R("R18", "evidence_for", ["E12"], "C1", "valid", "God present; nothing in the texts requires light to be present")
R("R19", "evidence_for", ["E12", "E13"], "C2", "valid", "Around (Ps 18:11) versus in (1 John 1:5)", joint=True)
R("R20", "evidence_for", ["E9", "E10"], "C3", "valid", "Hand-covering and veil: deliberate limitation and attenuation of manifestation", joint=True)
R("R21", "infers", ["C3", "E11", "E12"], "C4", "questionable", "Unapproachable light (1 Tim 6:16) presented to creatures as thick darkness would instantiate C3's pattern; the identification of Ps 18:11's darkness with that pattern is inference", joint=True)
R("R22", "evidence_for", ["E14", "E15"], "H1", "valid", "Explicit reasoning from past deliverance to present and future trust", joint=True)
R("R23", "evidence_for", ["E16", "E17"], "H2", "questionable", "Learned contentment across states; soldierly endurance; widening range is implied, not stated", joint=True)
R("R24", "evidence_for", ["E18"], "H3", "questionable", "A change in the receiver; 'capacity to receive' is the hypothesis's wording")
R("R25", "qualifies", ["E19"], "H3", "valid", "Gifts remain gifts")
R("R26", "evidence_for", ["E20", "E21"], "P1", "valid", "Plural heavens; third heaven; God not contained", joint=True)
R("R27", "evidence_for", ["E20", "E22"], "P2", "questionable", "Paradise; 'heaven itself... the presence of God'; Paul gives no enumeration", joint=True)
R("R28", "evidence_for", ["E22", "E23"], "P3", "valid", "Hebrews and John 6:32 fit the pattern", joint=True)
R("R29", "qualifies", ["E24", "E25"], "P3", "valid", "John 1:9's contrast is with a witness, not created light; 1 Thess 1:9 is genuine-versus-false: the adjective does not reliably mark priority", joint=True)
R("R30", "evidence_for", ["E26", "E22"], "P4", "questionable", "Marriage and the tabernacle are Scripture-warranted candidate cases; generalisation remains rejected", joint=True)
R("R31", "qualifies", ["E27"], "P4", "valid", "2 Cor 4:6 states a correspondence, not its kind")

rec = {"schema_version": "1.0",
       "inquiry": {"question": "After the author's refinement of 19 December 2026, how do the refined CBO 2.9 candidates fare, and which 2.9 verdicts must be revised?",
                   "target": "V0",
                   "scope": "KJV textual warrant (retrieved), Ed's completed Hebrew cases, CBO premises, established physics where relevant; reconstruction of the author's hypotheses on their own terms before challenge",
                   "out_of_scope": ["Greek lexical study (Ed outstanding)", "history of interpretation of the three heavens", "predestination mechanics"],
                   "definitions": {"non-manifest": "always indexed by category: created foundation of physical order versus heavenly or spiritual order"}},
       "config": {"low_band_max": 1, "stability_tolerance": 1, "required_rounds": 3, "require_distinct_lenses": True},
       "premises": [{"id": "B1p", "text": "The CBO's declared premises: Scripture as highest authority; Creator-creature distinction; spiritual order prior in being and purpose; substrate created and non-spiritual; E.10 relations",
                     "class": "background", "designated_by": "source", "scope_notes": "Author premises of the book; verdicts are stated within them, not fixed by the invoking user"}],
       "units": units, "evidence": ev, "relations": rel,
       "regions": [
           {"id": "G1", "name": "witness", "members": ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"], "coherence": {"C": s(5, "no contradiction once processes distinguished"), "A": s(4, "dense anchors; W4 mechanism open"), "U": s(2, "W4")}, "aggregation_rule": "A = min over critical path; U = max"},
           {"id": "G2", "name": "darkness", "members": ["D1", "D2", "D3", "D4", "D5", "D5x", "D6", "D7", "M1"], "coherence": {"C": s(4, "compatible if not conflated"), "A": s(2, "D3-D5 lack direct anchors"), "U": s(4, "interface open; receiver question")}, "aggregation_rule": "per-concept; not averaged"},
           {"id": "G3", "name": "covering", "members": ["C1", "C2", "C3", "C4"], "coherence": {"C": s(5, "corrections remove a false contradiction"), "A": s(4, "C3 explicit"), "U": s(3, "C4 identification")}, "aggregation_rule": "A = min; U = max"},
           {"id": "G4", "name": "hope", "members": ["H1", "H2", "H3", "H4"], "coherence": {"C": s(5, "consistent with Rom 5 ground"), "A": s(3, "H1 strong; H2, H3 inferential"), "U": s(2, "Greek terms")}, "aggregation_rule": "per-unit"},
           {"id": "G5", "name": "heavenly referent", "members": ["P1", "P2", "P3", "P4"], "coherence": {"C": s(4, "no conflict with substrate distinction"), "A": s(3, "P1 strong; P3 weakened"), "U": s(3, "Ed Greek")}, "aggregation_rule": "per-unit"}],
       "global": {"coherence": {"C": s(5, "refinements remove two false contradictions and one misreconstruction"), "P": s(4, "seven-concept and seven-process distinctions raise precision"), "A": s(3, "mixed by cluster"), "R": s(4, "wide reach"), "D": s(2, "few direct discriminators; accepted under M1"), "U": s(4, "Ed Greek and interface open")},
                  "coverage_gaps": ["Greek and LXX evidence (Ed outstanding)", "history of interpretation (three heavens; Augustine on privation)", "D3's receiver question unexamined in physics literature"],
                  "external_conflicts": ["E8 against D5x only (not against D3 or D5)"]},
       "verdict": {"status": "multiple_surviving", "conditional_on": [], "stop_reason": "scope_limit",
                   "summary": "W8 supported-qualified (conditional on W4) and no longer in dissonance with Romans 10:17; D3 and D5 unresolved, not rejected (2.9's physics verdict applied only to D5x); D3 carries an open receiver question; C1 and C2 correct 2.9's reasoning; C4 coherent and textually motivated by C3, unresolved; H1 well anchored, H2 and H3 qualified; P1 supported; P2 a supported interpretation, not explicit; P3 weakened (John 1:9) though John 6:32 and Hebrews fit; P4 open programme."},
       "deferred": [{"id": "X1", "item": "Ed Greek: alethinos, phos, skotos, thlipsis-hypomone-dokime-elpis, ouranos", "reason": "not done"},
                    {"id": "X2", "item": "Receiver-relativity of darkness for D3", "reason": "needs physics and philosophy-of-perception work"},
                    {"id": "X3", "item": "History of interpretation of the three heavens", "reason": "outside this pass"}],
       "assessment_log": [{"step": 1, "note": "author's hypotheses reconstructed before challenge (section 3 of direction)"},
                          {"step": 2, "note": "2.9 verdicts on P6/Rom 10:17, substrate rest and Ps 18/1 John revisited; changes due to corrected structure, not rescoping"},
                          {"step": 3, "note": "new retrieved evidence: John 1:8-9, John 6:32, Ex 33:20-23, Ex 34:29-35, 1 Tim 6:16, 1 Sam 17:37, 2 Cor 1:8-10"}]}

Path(__file__).with_name("cbo291-author-refinement.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
print(f"wrote cbo291-author-refinement.json: {len(units)} units, {len(ev)} evidence, {len(rel)} relations")
