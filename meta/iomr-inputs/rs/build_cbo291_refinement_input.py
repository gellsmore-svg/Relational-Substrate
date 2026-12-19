"""Build the CBO 2.9.1 candidate model refinement from the author's direction of 19 December 2026.

Writes ``cbo291-author-refinement-candidate-input.json``: one ordered change list that, applied
after the reconciled 2.9 living view (``rehearse_cbo29_living_view.py``), preserves the author's
new distinctions. It reuses every existing identity: refinements of 19 December records are
``update_record`` patches (SCL keeps each record's prior digest and provenance), and new
distinctions are new records. Nothing here approves anything; the rehearsal proposes and previews
only. Run: ``python3 build_cbo291_refinement_input.py`` (no arguments).
"""

import json
from pathlib import Path

ALIAS = "author-ontological-refinement-20261219"
PATH = "meta/iomr-inputs/rs/author-ontological-refinement-2026-12-19.md"
SOURCE_REF = "78245854dd0a69f8c801b990eddf71e9267e6fa1"
OLD_ALIAS = "author-divine-ontological-intent-20261219"
OLD_PATH = "meta/iomr-inputs/rs/author-divine-ontological-intent-2026-12-19.md"
INFERENCE = ("Assistant-articulated record of the author's written direction of 19 December 2026 "
             "(CBO 2.9.1 refinement); no authenticated semantic adoption.")


def cite(anchor, alias=ALIAS, path=PATH):
    return f"{alias}:{path}#{anchor}"


def epistemic(statement_type, role, rationale, anchors, applicability, kind="unresolved", extra_attr=()):
    return {
        "statement_type": statement_type,
        "adoption": "provisional",
        "warrants": [{"kind": kind, "grounds": [], "rationale": rationale}],
        "roles": [role],
        "attribution": [cite(a) for a in anchors] + list(extra_attr),
        "applicability": applicability,
    }


def new(rid, name, description, statement_type, role, rationale, anchors, applicability, basis="inferred"):
    metadata = {
        "basis": basis,
        "evidence": [cite(a) for a in anchors],
        "epistemic": epistemic(statement_type, role, rationale, anchors, applicability),
    }
    if basis == "inferred":
        metadata["inference"] = INFERENCE
    return {"op": "add_record", "record": {"id": rid, "type": "Proposition", "name": name,
                                           "description": description, "status": "proposed",
                                           "metadata": metadata}}


def revise(rid, description, statement_type, role, rationale, anchors, applicability, old_anchor,
           basis="inferred", name=None):
    """Refine an existing 19 December record; the old evidence is kept beside the new."""
    old = cite(old_anchor, OLD_ALIAS, OLD_PATH)
    metadata = {
        "basis": basis,
        "evidence": [old] + [cite(a) for a in anchors],
        "epistemic": epistemic(statement_type, role, rationale, anchors, applicability, extra_attr=[old]),
        "inference": INFERENCE if basis == "inferred" else None,
    }
    patch = {"description": description, "metadata": metadata}
    if name:
        patch["name"] = name
    return {"op": "update_record", "id": rid, "patch": patch}


def link(source, target, rationale, kind="depends_on"):
    return {"op": "add_relationship", "relationship": {
        "id": f"{source}-{kind}-{target}", "type": kind, "from": source, "to": target, "rationale": rationale}}


def question(text, context, blocks, anchor, risk="Medium", owner="Book author"):
    return {"op": "add_question", "question": {
        "Question": text, "Context": context, "Raised by": "Author direction (CBO 2.9.1 refinement)",
        "Date raised": "2026-12-19", "Status": "open", "Risk Level": risk, "Owner": owner,
        "Blocks": blocks, "Resolution": "unresolved", "Evidence": cite(anchor)}}


W = "The ontological foundation of Christian witness"
D = "Darkness and the manifestation interface"
S = "Substrate inactivity and the limits of creaturely inquiry"
C = "Darkness, divine covering and non-manifestation"
H = "Transformative endurance, growth and consolidation of hope"
R = "Cross-ontological representation and the heavenly referent"
X = "Additional exegetical and semantic precision"
E = "Ed integration"
THEO = "RS/CBO candidate within the scoped theological inquiry; no automatic admission as a coherence factor."

changes = [
    {"op": "declare_source", "source": {"alias": ALIAS, "path": PATH, "ref": SOURCE_REF}},

    # --- 1. Witness -------------------------------------------------------------------------
    revise("proposition-rs-witness-foundation",
           "The manifestation of the life of Christ within a person is itself a substantive ontological witness, "
           "independently of deliberate verbal communication: a person increasingly conformed to Christ may manifest "
           "something of the coherence of humanity as God intended it, which another may recognise through their own "
           "created constitution, potentially consequentially before any explicit proclamation. The same transformed "
           "existence also grounds the integrity and credibility of proclamation, which it does not replace. Romans "
           "10:17 (faith through hearing) is complementary, not in dissonance. Regeneration remains God's work; "
           "recognition is not saving faith or acceptance. Persons and churches shine within fallen creation; the "
           "renewal of creation remains future.",
           "inference", "cbo:ontological-inference",
           "Author-stated position (19 Dec refinement): Matt 5:14-16; 1 Pet 3:1-2; 2 Cor 3:2-3; 2 Cor 4:2, 10-11; "
           "John 17:20-23; 1 Thess 1:5; Rom 10:14-17 complementary. Gravity and value to be conveyed, not reduced to "
           "credibility. Mechanism of recognition unestablished.",
           [W], THEO, "Six proposed principles", basis="stated"),
    new("proposition-rs-witness-processes",
        "Distinguished processes of witness",
        "Seven distinguishable relationships and processes, complementary rather than alternative accounts of one "
        "event: (1) ontological transformation of a person by God; (2) embodied manifestation of the life of Christ; "
        "(3) relational encounter of another person with that manifestation; (4) ontological recognition through "
        "retained created constitution; (5) verbal proclamation; (6) faith through hearing the word of God (Rom "
        "10:17); (7) spiritual regeneration through divine agency alone. None entails another automatically.",
        "definition", "cbo:working-definition",
        "Author-stated distinctions (19 Dec refinement). Definitional; scriptural anchors as for witness foundation.",
        [W], THEO, basis="stated"),
    revise("proposition-rs-ontological-recognition",
           "A person encountering a greater coherence of humanity as God intended may recognise something of its "
           "truth, beauty and ontological correctness through correspondence with their own retained created "
           "constitution, independently of and possibly before explicit teaching. Recognition is not acceptance, is "
           "not the Spirit's conviction, can be blocked or refused, and does not automatically constitute saving faith.",
           "hypothesis", "cbo:working-hypothesis",
           "Gen 1:26-27; Rom 2:14-15; 2 Cor 4:2-4; John 3:19-21; John 16:8. No demonstrated mechanism; rival "
           "explanations (ordinary social perception) and contrary responses to be tested.",
           [W], THEO, "Six proposed principles"),

    # --- 2-4. Darkness ----------------------------------------------------------------------
    new("proposition-rs-darkness-optical-absence",
        "Darkness as optical absence",
        "Concept 1 of seven: physical darkness as the observable absence or insufficiency of illumination. Certain at "
        "the physical level and the ordinary meaning of the Hebrew hoshekh (Ed). Compatible with, not a rival "
        "definition of, the deeper candidates; observational adequacy does not settle their ontology.",
        "observation", "cbo:empirical-observation",
        "Ordinary optics; Ed or-hoshekh case (b19470b): 'obscurity, where there is too little light to see by'.",
        [D], "Physical level only; no claim about what, if anything, underlies optical absence.", basis="stated"),
    new("proposition-rs-darkness-created-condition",
        "Darkness as a definite condition of created order",
        "Concept 2 of seven: darkness, at least in Genesis 1:2, as a real, nameable, bounded condition of the created "
        "(manifest) world, not nothing and not a substance: divided from light, named Night, given a place and bound, "
        "and created (Isa 45:7). Distinct from concept 3, which concerns an underlying state on the non-manifest side "
        "of the manifestation interface.",
        "inference", "cbo:ontological-inference",
        "CBO 2.8.2 Ch 1 reading (author-adopted), bounded in 2.9: Gen 1:2-5; Job 38:19-20; Isa 45:7; Ed or-hoshekh. "
        "Grounds-mapping requested by the author (9 Dec). Does not decide state versus regional condition.",
        [D], "Manifest created order; no claim about substrate depth.", basis="stated"),
    revise("proposition-rs-darkness-hidden-state",
           "Concept 3 of seven, the author's hypothesis: physical darkness may correspond to a particular, definite "
           "underlying relational state on the invisible (non-manifest) side of the manifestation interface, of which "
           "darkness is the manifestation or perceptible consequence. Distinct from optical absence (concept 1), from "
           "darkness as a condition of the manifest world (concept 2), from an independent entity (concept 4), from "
           "rest/inactivity as a possible characteristic of that state (concept 5) and from non-manifestation as a "
           "cross-category structure (concept 6). Observational equivalence with optical absence would not establish "
           "ontological equivalence; absence of direct discrimination justifies neither adoption nor rejection.",
           "hypothesis", "cbo:working-hypothesis",
           "Job 38:19-20; Gen 1:2-5; Isa 45:7; Heb 11:3 motivate. No text locates darkness in the substrate. Warrant, "
           "if any, would come from coherence, constraining relationships, indirect consequences and revelation; "
           "direct experimental access may be unavailable (open, not established).",
           [D, S], THEO, "Darkness, concealment and the manifestation boundary", basis="stated",
           name="Darkness as a definite underlying non-manifest relational state"),
    revise("proposition-rs-darkness-entity",
           "Concept 4 of seven: whether darkness is itself an ontological entity, or whether entity-like scriptural "
           "descriptions (sent, covering, having a place, 'the power of darkness') refer to a condition, a state or "
           "another relation. Grammatical personification or agency does not entail an entity. If an entity, created "
           "(Isa 45:7), never co-eternal with God.",
           "hypothesis", "cbo:open-question",
           "Job 38:19-20; Isa 45:7; Ps 105:28; Col 1:13. Ed or-hoshekh found no textual anchor for substance; "
           "kept open, not rejected.",
           [D], THEO, "Darkness, concealment and the manifestation boundary"),
    revise("proposition-rs-darkness-rest",
           "Concept 5 of seven: rest or inactivity as a possible characteristic or mechanism of the underlying "
           "relational state of concept 3. The question is whether a particular underlying state, possibly "
           "characterised by rest, has darkness as its manifestation or perceptible consequence. It does not propose "
           "that all substrate activity ceases where it is dark, that dark environments contain no physical activity, "
           "or merely that a conventional light-bearing mode is unexcited. Observational, ontological and mechanistic "
           "equivalence are distinct; neither the state nor its mechanism is established, and no scale is asserted.",
           "hypothesis", "cbo:mechanism-candidate",
           "Depends on the hidden-state and interface hypotheses. Not to be converted into a negative verdict because "
           "its mechanism cannot presently be demonstrated; equally not adopted without warrant.",
           [D, S], THEO, "Darkness, concealment and the manifestation boundary", basis="stated"),
    revise("proposition-rs-darkness-concealment",
           "Concept 6 of seven: non-manifestation or limited access as a possible recurring structural relationship "
           "across ontological categories (physical, epistemic, moral, divine covering). A promising but provisional "
           "structural correspondence, not asserted to hold necessarily at every level, not an identity of the levels, "
           "and not a lexical definition. Darkness is not equated with moral evil.",
           "hypothesis", "cbo:working-hypothesis",
           "Ex 20:21; Ps 18:11; Ps 104:20; Ps 139:11-12; Job 38:19-20; John 3:19-21; hard case Ex 10:21. Ed test "
           "(hiding/covering versus destruction vocabulary) not yet run.",
           [C], THEO, "Darkness, concealment and the manifestation boundary"),
    revise("proposition-rs-manifestation-interface",
           "Concept 7 of seven: a candidate interface between the manifest and non-manifest aspects of created "
           "physical reality. Conceptual; no two-substance architecture, scale or physical access mechanism is "
           "established. 'Non-manifest' must always name its category: the created non-manifest foundation of physical "
           "order is not the heavenly or spiritual order.",
           "hypothesis", "cbo:working-hypothesis",
           "Heb 11:3; 2 Cor 4:18 (different category); Appendix E.10 and RS #30. Keep access and constitution distinct.",
           [D, R], THEO, "Darkness, concealment and the manifestation boundary"),
    new("proposition-rs-equivalence-distinctions",
        "Equivalence, discrimination and access distinguished",
        "Observational equivalence (same observations), ontological equivalence (same reality), mechanistic "
        "equivalence (same mechanism), the ability to discriminate between competing accounts, and the ability to "
        "access an underlying ontology directly are distinct. Observational equivalence does not establish ontological "
        "equivalence. Absence of direct empirical discrimination justifies neither adoption nor rejection of an "
        "ontological hypothesis; an inferred ontology may acquire warrant through coherence, constraining "
        "relationships, indirect consequences and scriptural revelation without direct experimental access. Whether "
        "some aspects of the non-manifest order are intrinsically inaccessible is a possibility to investigate, not an "
        "established boundary.",
        "inference", "cbo:methodological-principle",
        "Author-stated methodological direction (19 Dec refinement); consistent with RS #30 (current versus intrinsic "
        "limits) and the CBO four kinds of absence.",
        [S], "Research methodology for all hypotheses about non-manifest order.", basis="stated"),
    new("proposition-rs-divine-covering-attenuation",
        "Divine covering as attenuation of manifested glory",
        "Open hypothesis: darkness associated with divine covering (Ex 20:21; Ps 18:11; 1 Kings 8:12) might represent "
        "an attenuation, withholding or limitation of the manifestation of divine glory to creaturely perception, "
        "perhaps extreme. Never a diminution of God's intrinsic glory or nature. God's presence within darkness does "
        "not exclude physical absence of illumination, and darkness around God and no darkness in God are not "
        "contradictory even before category or sense is distinguished. Mechanism, magnitude and constitution are not "
        "established.",
        "hypothesis", "cbo:working-hypothesis",
        "Ex 33:18-23; Ex 20:21; Ps 18:11; 1 Kings 8:12; 1 Tim 6:16; 1 John 1:5; Ps 139:11-12 to be examined. Author "
        "exploratory question.",
        [C], THEO),
    new("proposition-rs-manifestation-distinctions",
        "Divine reality, manifested glory and creaturely reception distinguished",
        "Distinguish: divine reality itself; divine glory as manifested; the capacity of a creature to receive that "
        "manifestation; deliberate divine concealment or limitation of manifestation; physical darkness; moral "
        "darkness. Statements about one are not transferred to another without warrant.",
        "definition", "cbo:working-definition",
        "Author-stated distinctions (19 Dec refinement). Ezek 1:28's layered 'appearance of the likeness of the glory' "
        "is a scriptural precedent for the distinction between manifestation and reality.",
        [C], THEO, basis="stated"),

    # --- 5. Hope ----------------------------------------------------------------------------
    revise("proposition-rs-endurance-chain",
           "Romans 5:1-5: hope already held through faith (v. 2) is tested in tribulation; steadfast endurance, tested "
           "character (experience) and a further development of hope follow; hope does not put to shame because the "
           "love of God is shed abroad by the Holy Spirit. Hope is present before and after the sequence. Distinguish "
           "hope held, the testing circumstances, endurance, tested character, subsequent development of hope, and "
           "divine love as the ground. Suffering is not an automatic or universal mechanism of transformation.",
           "premise", "cbo:theological-constraint",
           "Rom 5:1-5; original-language terms and causal syntax to be checked by Ed. The author's earlier paper From "
           "Tribulation to Hope: a verbatim copy has not been located (substance from the author's account).",
           [H, X], THEO, "Transformative endurance: From Tribulation to Hope"),
    new("proposition-rs-hope-consolidation",
        "Consolidation of hope",
        "Proposed process: when comparable pressures recur, previous experience of enduring them in faith may "
        "strengthen and substantiate hope, since the person does not meet the later circumstance with the same "
        "experiential constitution; it may contribute to a more stable expectation of God's faithfulness. A proposed "
        "description of ontological transformation, not a universal psychological law; not mechanically guaranteed by "
        "suffering; distinct from the fulfilment of what is hoped for.",
        "hypothesis", "cbo:working-hypothesis",
        "Rom 5:3-5; 2 Cor 1:8-10; 1 Sam 17:37; Ps 77:10-12 to be examined. No universal chain established.",
        [H], THEO),
    new("proposition-rs-hope-expansion",
        "Expansion of hope",
        "Proposed process: through transformative experience a person may develop a greater capacity to hope in "
        "circumstances beyond those previously encountered; the boundaries of what they can face in faith may be "
        "extended. Growth extends capacity; consolidation establishes and integrates it; repeated experience may "
        "contribute to consolidation and qualitatively new experience to expansion. Not mechanically guaranteed; not "
        "a universal law; distinct from fulfilment; God's faithfulness, love and agency remain foundational.",
        "hypothesis", "cbo:working-hypothesis",
        "Rom 5:3-5; Rom 15:13; 2 Cor 4:16-18; Phil 4:11-13 to be examined.",
        [H], THEO),
    revise("proposition-rs-endurance-reception",
           "Ontological growth through transformative endurance may increase a person's capacity to receive, "
           "appreciate and faithfully respond to God's blessings, with joy and thanksgiving rather than entitlement or "
           "indifference. Investigate the relations between transformative endurance, tested character, consolidation "
           "and expansion of hope, capacity to receive, divine blessing, joy and thanksgiving, and embodied witness. "
           "Capacity to receive is not earning, meriting or causing God's gifts; suffering is neither intrinsically "
           "good nor universally necessary.",
           "hypothesis", "cbo:working-hypothesis",
           "Heb 10:35-36; Heb 12:5-11 (esp. v. 10, partakers of his holiness); Jas 1:2-4, 12, 17; 2 Tim 2:3; "
           "Gal 6:9; Rom 12:12; John 16:22-24; Rom 6:23. 'Capacity to receive' is the hypothesis's wording.",
           [H], THEO, "Transformative endurance: From Tribulation to Hope", basis="stated"),

    # --- 6-7. Representation and the heavenly referent ---------------------------------------
    revise("proposition-rs-representation-direction",
           "Distinguish linguistic metaphor, structural correspondence, designed ontological representation, "
           "typological correspondence, causal or consequential relationship, and ontological identity (rejected). "
           "Physical realities may be deliberately constituted to correspond to realities prior in being and purpose; "
           "Scripture may use an earthly phenomenon to communicate a heavenly reality precisely because the phenomenon "
           "was so constituted. This ontological direction is distinct from, and compatible with, the ordinary "
           "linguistic direction of metaphor; neither entails the other, and no relation is inferred from another.",
           "hypothesis", "cbo:working-hypothesis",
           "Heb 8:5; 9:24; Rom 1:20; Ps 19:1-4; 2 Cor 4:6. Precedent, not demonstration of universal design.",
           [R], THEO, "Cross-ontological representation"),
    revise("proposition-rs-light-representation",
           "Physical light may be a deliberately created representation of aspects of a prior spiritual reality. Light "
           "and the tabernacle may be examples of a wider relationship between realities within physical creation and "
           "prior heavenly realities (see proposition-rs-representation-programme). Investigate metaphorical, "
           "structural, typological and consequential alternatives rather than assuming a shared mechanism.",
           "hypothesis", "cbo:working-hypothesis",
           "Gen 1:3; 2 Cor 4:6; John 1:9; Rev 21:23; 22:5. Ed Greek study (phos, skotos, alethinos) outstanding.",
           [R], THEO, "Cross-ontological representation"),
    revise("proposition-rs-creation-light-heart",
           "2 Corinthians 4:6 explicitly connects God's command that light shine out of darkness with God's shining in "
           "hearts to give knowledge of His glory in Christ. The verse states the correspondence; it does not itself "
           "state every feature of the proposed ontological relationship (designed representation, direction of "
           "being). Distinguish the manifestation of light itself (Gen 1:3) from the manifestation of other realities "
           "through light.",
           "premise", "cbo:theological-constraint",
           "2 Cor 4:6; Gen 1:3. Textual association established; ontology of the correspondence investigated separately.",
           [X], THEO, "Cross-ontological representation"),
    new("proposition-rs-representation-programme",
        "Designed representation as an open research programme",
        "Open research programme, not a universal assertion: investigate whether particular material realities were "
        "intentionally constituted to represent particular heavenly realities, examining the direction, nature, "
        "purpose and warrant of each proposed relationship case by case, beyond light and the tabernacle where "
        "Scripture warrants it. Hebrews 8:5 is a precedent; its generalisation to all creation remains rejected.",
        "hypothesis", "cbo:working-hypothesis",
        "Heb 8:5; 9:23-24; 10:1; Col 2:17; Rom 1:20; Ps 19:1-4. Candidate cases to be proposed with their own warrant.",
        [R], THEO, basis="stated"),
    new("proposition-rs-alethinos-inquiry",
        "The language of true realities and their representations",
        "Inquiry into alethinos ('true') in John 1:9; 6:32; 15:1 and Heb 8:2; 9:24: whether Scripture consistently "
        "calls a prior heavenly reality 'true' and an earthly one its figure. The adjective is not assumed always to "
        "denote ontological priority (it may mean genuine, faithful or real as opposed to false).",
        "hypothesis", "cbo:open-question",
        "Discriminator proposed in CBO 2.9 Ch 17; untested; requires Ed Greek study.",
        [R], THEO),
    new("proposition-rs-heavenly-referents",
        "Heavenly referents distinguished",
        "Distinguish the visible heavens; the created physical cosmos; the non-manifest foundation of physical creation "
        "(created, not spiritual); heavenly or spiritual realities; the third heaven (2 Cor 12:2-4); and God's own "
        "nature and presence. Not every biblical occurrence of 'heaven' denotes the same referent. The invisible "
        "substrate is never identified with the heavenly or spiritual order, and God is not ontologically confined to "
        "any location (1 Kings 8:27).",
        "definition", "cbo:working-definition",
        "Author-stated distinctions (19 Dec refinement): Gen 1:1, 8, 14; Ps 19:1; 2 Cor 12:2-4; Heb 8:1-2; "
        "1 Kings 8:27; Isa 66:1. Lexical study by Ed outstanding.",
        [R], THEO, basis="stated"),
    new("proposition-rs-third-heaven-dwelling",
        "The third heaven as God's heavenly dwelling",
        "In the author's developing framework, the 'third heaven' of 2 Corinthians 12:2-4, also called paradise, "
        "refers to God's heavenly dwelling: a heavenly referent distinct from the visible heavens and the created "
        "cosmos, and a candidate referent of the 'heavenly things' of Hebrews 8:5. An interpretation under "
        "investigation; it does not confine God to a place.",
        "hypothesis", "cbo:working-hypothesis",
        "2 Cor 12:2-4; Heb 8:1-5; 9:24; Deut 10:14; 1 Kings 8:27, 30. Traditional readings (three heavens: "
        "atmosphere, stars, God's presence) to be compared; Paul gives no enumeration.",
        [R], THEO, basis="stated"),
    revise("proposition-rs-ontological-healing",
           "Working term for progressive transformation of the person towards conformity to Christ by God. Because it "
           "concerns the whole embodied person, emotional, relational, cognitive and bodily consequences are possible, "
           "but no empirical generalisation about them is asserted, no biological mechanism is proposed, and bodily "
           "health in mortal life is not promised.",
           "definition", "cbo:working-definition",
           "Col 3:10; Mal 4:2; 2 Cor 4:10-11; 2 Cor 12:7-9. Physiology not established.",
           [X], THEO, "Divine ontological intent"),
]

changes += [
    link("proposition-rs-witness-foundation", "proposition-rs-witness-processes",
         "The foundation claim is stated in terms of the seven distinguished processes."),
    link("proposition-rs-witness-foundation", "proposition-rs-ontological-recognition",
         "Witness from being is consequential through possible recognition by another."),
    link("proposition-rs-darkness-hidden-state", "proposition-rs-equivalence-distinctions",
         "The hidden-state hypothesis is assessed under the equivalence and access distinctions."),
    link("proposition-rs-darkness-rest", "proposition-rs-equivalence-distinctions",
         "Rest is a candidate mechanism; mechanistic and observational equivalence must be kept apart."),
    link("proposition-rs-darkness-created-condition", "proposition-rs-darkness-optical-absence",
         "The created-condition reading presupposes, and goes beyond, the physical sense."),
    link("proposition-rs-equivalence-distinctions", "proposition-creaturely-inquiry-boundary",
         "Extends RS #30's limits-of-inquiry candidate with the equivalence and access distinctions."),
    link("proposition-rs-divine-covering-attenuation", "proposition-rs-manifestation-distinctions",
         "Attenuation is stated in terms of manifested glory versus divine reality and creaturely capacity."),
    link("proposition-rs-divine-covering-attenuation", "proposition-rs-darkness-concealment",
         "Divine covering is the hardest test case of the non-manifestation correspondence."),
    link("proposition-rs-hope-consolidation", "proposition-rs-endurance-chain",
         "Consolidation extends the Romans 5 sequence."),
    link("proposition-rs-hope-expansion", "proposition-rs-endurance-chain",
         "Expansion extends the Romans 5 sequence."),
    link("proposition-rs-endurance-reception", "proposition-rs-hope-expansion",
         "Increased capacity to receive is investigated alongside the growth of hope."),
    link("proposition-rs-representation-programme", "proposition-rs-representation-direction",
         "The programme applies the distinction of directions case by case."),
    link("proposition-rs-light-representation", "proposition-rs-representation-programme",
         "Light is one candidate case within the wider programme."),
    link("proposition-rs-alethinos-inquiry", "proposition-rs-representation-direction",
         "A proposed textual discriminator for designed representation."),
    link("proposition-rs-third-heaven-dwelling", "proposition-rs-heavenly-referents",
         "The third heaven is one of the distinguished heavenly referents."),
    link("proposition-rs-representation-programme", "proposition-rs-heavenly-referents",
         "Each proposed representation must name its heavenly referent precisely."),
    link("proposition-rs-manifestation-interface", "proposition-rs-heavenly-referents",
         "The non-manifest foundation of physical order is distinguished from heavenly realities."),

    question("Do the seven darkness concepts (optical absence; definite condition of created order; underlying "
             "non-manifest relational state; entity; rest/inactivity; cross-category non-manifestation; manifestation "
             "interface) bear on one another, and which combinations are coherent?",
             "Refines the 2.9 question 'Can darkness be distinguished as entity, condition, optical absence, "
             "rest/inactivity or non-manifestation?'. Concepts are not necessarily exclusive but must not be conflated.",
             "proposition-rs-darkness-hidden-state", D),
    question("If an underlying relational state were observationally equivalent to optical absence, what indirect "
             "consequences, constraining relationships or scriptural warrant could bear on it?",
             "Refines the 2.9 question 'What would discriminate an inaccessible underlying condition from ordinary "
             "optical absence?'. Absence of direct discrimination justifies neither adoption nor rejection; intrinsic "
             "inaccessibility is a possibility, not an established boundary.",
             "proposition-rs-darkness-rest", S),
    question("Might divine covering represent an attenuation, withholding or limitation of the manifestation of divine "
             "glory to creaturely perception, and how does it relate to the creature's capacity to receive?",
             "Exploratory; never a diminution of intrinsic glory. Examine Ex 33:18-23, Ex 20:21, Ps 18:11, 1 Kings "
             "8:12, 1 Tim 6:16.", "proposition-rs-divine-covering-attenuation", C),
    question("How are the growth (expansion) and consolidation of hope related, and how do they bear on capacity to "
             "receive, joy, thanksgiving and embodied witness?",
             "Repeated experience may consolidate; qualitatively new experience may expand. Neither mechanically "
             "guaranteed; distinct from fulfilment.", "proposition-rs-hope-expansion", H),
    question("Which biblical uses of 'heaven' denote which referents, and what is the significance of the third heaven "
             "of 2 Corinthians 12:2-4 for the heavenly referent of designed representation?",
             "Visible heavens, cosmos, non-manifest foundation, heavenly realities, third heaven, God's nature and "
             "presence are distinct; God is not confined to a place.", "proposition-rs-third-heaven-dwelling", R),
    question("Which material realities beyond light and the tabernacle does Scripture warrant as designed "
             "representations of particular heavenly realities, and does alethinos mark ontological priority?",
             "Open research programme; case-by-case warrant; Heb 8:5 generalisation remains rejected.",
             "proposition-rs-representation-programme", R),
    question("Should Ed's cross-domain correspondence mandate extend to growth and consolidation of hope, capacity to "
             "receive, divine covering and attenuation of manifestation, heavenly referents and the third heaven, "
             "designed representation across categories, and the semantics of relations between biblical referents?",
             "Ed stays independent of RS and must separate explicit statement, lexical interpretation, theological "
             "inference and ontological hypothesis. The living book does not wait for Ed.",
             "none (research-routing question for Ed; no RS record is blocked)", E, owner="Ed research owner"),
]

out = Path(__file__).with_name("cbo291-author-refinement-candidate-input.json")
out.write_text(json.dumps({"title": "CBO 2.9.1 author-directed ontological refinement (19 December 2026)",
                           "changes": changes}, indent=1, ensure_ascii=False) + "\n")
print(f"wrote {out.name}: {len(changes)} changes")
