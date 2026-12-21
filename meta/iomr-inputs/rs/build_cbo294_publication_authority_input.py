"""Build the CBO 2.9.4 publication-authority correction.

The author has directed that entry into the CBO IOMR model is authority to publish the material.
This input retires the separate publication-maturity/approval axis while retaining epistemic status.
Run: ``python3 build_cbo294_publication_authority_input.py`` (no arguments).
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALIAS = "author-publication-authority-20261221"
PATH = "meta/iomr-inputs/rs/author-publication-authority-2026-12-21.md"
SOURCE_REF = "808463d9c8f18cf5438f91d8bb3cbf65e4db24b5"


def update(record_id, **patch):
    return {"op": "update_record", "id": record_id, "patch": patch}


changes = [
    {"op": "declare_source", "source": {"alias": ALIAS, "path": PATH, "ref": SOURCE_REF}},
    update(
        "policy-cbo-living-model-coverage",
        name="Publication authority and epistemic status are distinct",
        description=(
            "Author direction to place material in the CBO IOMR model authorises its publication. "
            "The book SHALL preserve the epistemic and argumentative status of definitions, constraints, "
            "inferences, hypotheses, mechanism candidates, open questions, rejected readings and superseded "
            "history, but SHALL NOT turn those distinctions into a second authorial approval or maturity ladder. "
            "SCL lifecycle state is internal modelling evidence and does not qualify the author's publication authority."
        ),
    ),
    update(
        "requirement-cbo-living-model-coverage",
        name="Publish the author-directed model with explicit epistemic status",
        description=(
            "For each current substantive record in the canonical model and reconciled candidate view, locate its "
            "representation in the manuscript or appropriate appendix with its source, epistemic status, revision, "
            "dissonance and disposition. Treat the author's direction into the model as authority for publication. "
            "Do not describe modelled material as unapproved, unreviewed in its wording, awaiting author review or "
            "included without adoption. Retain rejected alternatives as rejected and superseded material as history."
        ),
    ),
    update(
        "requirement-cbo-release",
        name="Report checks without inventing a publication gate",
        description=(
            "The CBO revision workflow SHALL distinguish model structure checks, source verification, editorial "
            "review, author direction and publication checks. A structural SCL result establishes only what it checks. "
            "It SHALL NOT be used to deny, defer or apologise for publication authority already given by the author."
        ),
    ),
    update(
        "requirement-cbo-status",
        description=(
            "The revision SHALL distinguish scriptural and theological constraints, working definitions, hypotheses, "
            "observations, inferences, mechanism candidates, rejected readings and open questions, preserving the "
            "strength and limitations of each. These are epistemic or argumentative distinctions, not publication "
            "permissions. Neither elevation nor unjustified weakening is permitted."
        ),
    ),
    update(
        "outcome-cbo-governance",
        name="Material changes, status and uncertainty remain visible",
        description=(
            "The author and reader can see what changed, why, what the book currently says, what status each material "
            "claim has and which questions remain open, without an artificial approval workflow being inserted between "
            "author direction, the IOMR model and publication."
        ),
    ),
    update(
        "model-cbo-governance",
        name="Trace and revise the living book",
        description=(
            "An editorial interaction for CBO that carries author direction into the model and manuscript, preserves "
            "source and epistemic distinctions, and produces inspectable revision evidence. It is not a separate "
            "permission or approval ceremony."
        ),
    ),
]

out = HERE / "cbo294-publication-authority-input.json"
out.write_text(
    json.dumps(
        {"title": "CBO 2.9.4 publication authority and epistemic-status correction", "changes": changes},
        indent=2,
        ensure_ascii=False,
    )
    + "\n"
)
print(len(changes), "operations")
