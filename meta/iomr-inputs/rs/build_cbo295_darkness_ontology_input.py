"""Build the CBO 2.9.5 darkness-ontology and communication-order correction."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALIAS = "author-darkness-ontology-opening-20261221"
PATH = "meta/iomr-inputs/rs/author-darkness-ontology-and-opening-2026-12-21.md"
SOURCE_REF = "b4fc83b803d1c189698532f7f667974409a6c93b"


def update(record_id, foundation_change=False, **patch):
    operation = {"op": "update_record", "id": record_id, "patch": patch}
    if foundation_change:
        operation["foundation_change"] = True
    return operation


changes = [
    {"op": "declare_source", "source": {"alias": ALIAS, "path": PATH, "ref": SOURCE_REF}},
    update(
        "proposition-rs-darkness-optical-absence",
        name="Insufficient received illumination is an observation, not an ontology of darkness",
        description=(
            "At the level of a specified receiver, a dark environment may supply insufficient illumination for sight. "
            "This is an operational description of manifestation and reception, not a definition of what darkness is. "
            "It neither establishes a privation ontology nor competes with the author's positive ontological hypothesis."
        ),
    ),
    update(
        "proposition-rs-darkness-created-condition",
        name="Darkness is an ontologically real created reality",
        description=(
            "The author's positive working hypothesis is that darkness is an ontological thing: a real part of created "
            "reality, not merely the absence of light, insufficient illumination, or the state or condition of something "
            "else. Isaiah 45:7, Genesis 1:2-5 and Job 38:19-20 motivate the account without settling darkness's complete "
            "mode of being. Created ontological darkness is neither evil as such nor an uncreated rival to God."
        ),
    ),
    update(
        "proposition-rs-darkness-hidden-state",
        name="Physical darkness may manifest ontologically real darkness",
        description=(
            "The author's hypothesis is that physical darkness may be the manifestation or perceptible consequence of "
            "ontologically real created darkness associated with the invisible side of the manifestation interface. "
            "Darkness is not reduced to an underlying state: any relational state is a possible description or "
            "characteristic of the ontological reality. Receiver-relative optical conditions concern how darkness is "
            "manifested or encountered, not whether darkness is real in being."
        ),
    ),
    update(
        "proposition-rs-darkness-entity",
        name="Mode of being of ontologically real darkness",
        description=(
            "The author's hypothesis fixes darkness's positive ontological reality. What remains open is its exact mode "
            "of being: entity, relational reality, structure, substance or another created ontological kind. The lack of "
            "a verse specifying composition does not demote darkness to a privation. Nothing here implies an independent, "
            "evil, uncreated or co-eternal power."
        ),
    ),
    update(
        "proposition-rs-darkness-rest",
        name="Rest may characterise ontologically real darkness",
        description=(
            "Rest or inactivity may be a characteristic or mechanism of ontologically real darkness, or of the relational "
            "configuration through which it is manifested. This does not define darkness as a state, claim that every dark "
            "environment lacks physical activity, assert a scale, or settle a mechanism."
        ),
    ),
    update(
        "proposition-rs-darkness-concealment",
        name="Darkness and limited manifestation across categories",
        description=(
            "Non-manifestation or limited access may be a recurring structural relation across physical, epistemic, moral "
            "and divine-covering uses of darkness. This cross-category relation neither replaces the positive ontology of "
            "physical darkness nor makes every use ontologically identical. Darkness is not equated with moral evil."
        ),
    ),
    update(
        "requirement-cbo-assumption-hygiene",
        description=(
            "The revision SHALL distinguish observation, operational or mathematical description, theoretical "
            "interpretation and metaphysical commitment on every side. No premise enters the authorial account through AI "
            "familiarity, conventionality, credentials, consensus, publication volume or an undeclared worldview. In "
            "particular, insufficient received illumination SHALL NOT be promoted into a privation ontology of darkness."
        ),
    ),
    update(
        "requirement-cbo-symmetry",
        description=(
            "The revision SHALL apply equivalent evidential and logical standards claim by claim to the author's account "
            "and its rivals. A conventional account receives no reduced burden and a non-conventional account no increased "
            "burden merely through familiarity, institutional status or corpus frequency. Equal scrutiny does not imply "
            "equal evidential weight; actual observations and genuine counterevidence remain fully pertinent."
        ),
    ),
    update(
        "policy-cbo-fairness",
        name="Comparable burdens without corpus or credential privilege",
        description=(
            "Compare candidate accounts on the same observations and distinguish operational success from ontology. "
            "Scientific standing, credentials, consensus and familiarity are facts about reception, not evidence that an "
            "ontological interpretation is true. Reject both undeclared conventional privilege and artificial equality of evidence."
        ),
    ),
    update(
        "requirement-rs-ai-assumption-discipline",
        foundation_change=True,
        description=(
            "AI SHALL preserve the positive content of the author's model before challenging it, expose external "
            "assumptions and relevant counterevidence, and keep unresolved classifications open. It SHALL NOT turn a "
            "mainstream interpretation into an unannounced axiom, use corpus frequency or credentials as ontological "
            "evidence, attenuate an unfamiliar hypothesis into its familiar rival, or suppress legitimate criticism."
        ),
    ),
    update(
        "requirement-cbo-living-model-coverage",
        description=(
            "Represent every current substantive model record in the manuscript or appendix with its source, epistemic "
            "status, revision, dissonance and disposition. Preserve each author-directed claim's positive semantic content: "
            "status may qualify a hypothesis but SHALL NOT replace it with a weaker, familiar or corpus-preferred rival. "
            "Author direction into the model remains authority for publication."
        ),
    ),
    update(
        "requirement-cbo-constructive-purpose",
        description=(
            "The book SHALL establish and develop its load-bearing positive account in the order a reader needs it. A "
            "difficult subsidiary proposal SHALL be introduced where the book can connect, develop and test it, not placed "
            "near the opening and then left hanging. Chapter 1 establishes the foundational argument; the developed "
            "ontology of darkness belongs with the light, darkness and manifestation inquiry in Chapter 17."
        ),
    ),
]

out = HERE / "cbo295-darkness-ontology-input.json"
out.write_text(
    json.dumps(
        {"title": "CBO 2.9.5 darkness ontology, evidential symmetry and communication order", "changes": changes},
        indent=2,
        ensure_ascii=False,
    )
    + "\n"
)
print(len(changes), "operations")
