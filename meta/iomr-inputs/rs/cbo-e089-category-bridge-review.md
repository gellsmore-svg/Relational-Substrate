# E-089: four ways to relate categories without conflating them

The current optional preview cites Chapter 7's use of the distinction but not its introduction in [CBO 2.8.2 Chapter 1](https://github.com/gellsmore-svg/Relational-Substrate/blob/d2084057006cc8cea61c244f848b9e74996c8a9a/books/v2/manuscript/01-scripture-and-the-world.md#L129-L140). The table tests what the author's examples are doing. It does not add a claim that the book is right about each kind of connection.

| Relation | Worked distinction | Boundary |
| --- | --- | --- |
| Structural analogy | Light makes physical things visible; Christ makes truth known. The shared form is disclosure, not a common substance or process. Chapter 7 likewise compares retention across rock, blackbird and person. | A likeness of form does not establish mechanism, design, or how a new capacity originated. Optical recovery illustrates a physical case, not the spiritual claim. |
| Designed representation | Chapter 1 invokes Romans 1:20 for created things disclosing the invisible. The map analogy illustrates how something could do so without consciousness. | The resemblance does not prove it was designed to represent something. The passage is the author's basis for disclosure, not by itself grounds for every layer of E-061's priority claim or for identifying particular physical structures with spiritual realities. |
| Causal connection within embodied personhood | In E-090 the wrong of intentionally lying can be done by speaking. The same tongue movements in a rehearsal do not by themselves make a lie. | The example distinguishes the embodied means from the moral character of the act. It does not explain the mechanism of their connection or furnish a behavioural test of accountability. |
| Ontological identity, rejected in E-089 | The book rejects sameness of kind across these categories. A recovered optical relation and the question of whether this is the same individual pulse are a separate comparison within B1. | Rejecting sameness of kind across two categories does not by itself resolve lineage or numerical identity within a category. |

For review, try applying the test to a single sentence: “The new pulse recovers the original pattern, so resurrection preserves personal identity by the same mechanism.” The first clause may have scoped optical grounds; the second proposes both a shared mechanism and a criterion of identity, neither supplied by the first. This is a worked boundary check, not an independent reader result.

The optional attribution amendment below keeps E-061, E-089 and E-090 in their existing standing, points each to Chapter 1, and records precisely why each warrant is still unresolved. No new positive warrant, inference edge, doctrine or manuscript change. Rehearsal: 578 operations, both runs byte-identical, 454 locators resolved (418 line spans, 36 text anchors), zero SCL structural findings on the disposable projection-repaired checkout, no verified approval. Input to SCL: SHA-256 `b4f8a2bbaa10255ee10cf78433c75ef8ce28056cbc132b382f279ead4aabebf6`; preview revision `b39f17aa5a1e2e6c2ab1668cd029141ea9f9288ea9d669b49e429c7aa8840e0d`. The normal 576 and existing optional 578 are not replaced.

## Reproduce the attribution-only variant

Build the existing [optional input](assemble-cbo-optional-review.py), save this exact script as `refine-e089.py`, then run `python refine-e089.py /tmp/cbo-578-optional.json >/tmp/cbo-578-e089-review.json`. The guard rejects the normal 576 input or any changed optional input.

```python
"""Emit an unapproved attribution-only variant of the exact optional review input."""
import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("input", type=Path)
raw = parser.parse_args().input.read_bytes()
expected = "ab25f518206d6b9c1ea1962135a65087c0c8377a4ea5428bf63b77bbf46f2010"
if hashlib.sha256(raw).hexdigest() != expected:
    parser.error("expected exact 578-operation optional candidate")
d = json.loads(raw)
chapter = "cbo282-ch01:books/v2/manuscript/01-scripture-and-the-world.md"
changes = {
    "061": (
        "#L133-L136",
        "The author's designed-representation premise. Chapter 1 uses Romans 1:20 for creation's disclosure of the invisible; this attribution does not establish a one-to-one map or warrant every layer of the ontological priority and design claim.",
    ),
    "089": (
        "#L129-L140",
        "Track likeness of form, designed disclosure and causal connection as distinct claims needing distinct grounds. The book rejects sameness of kind across categories; physical lineage or numerical identity within a category is a separate question. Shared form establishes neither design, mechanism, identity nor origination.",
    ),
    "090": (
        "#L133-L140",
        "The lie example contrasts an intended wrong carried out by speech with mere tongue movement. The example makes the author's distinction concrete; it does not settle the physical-to-moral mechanism or establish an inference from observed speech alone.",
    ),
}
for number, (span, boundary) in changes.items():
    records = [op["record"] for op in d["changes"] if op["op"] == "add_record" and op["record"]["id"] == f"proposition-cbo-e-{number}"]
    assert len(records) == 1
    metadata = records[0]["metadata"]
    for cites in (metadata["evidence"], metadata["epistemic"]["attribution"]):
        assert chapter + span not in cites
        cites.append(chapter + span)
    unresolved = metadata["epistemic"]["warrants"]
    assert len(unresolved) == 1 and unresolved[0]["kind"] == "unresolved" and not unresolved[0]["grounds"]
    unresolved[0]["rationale"] = boundary
d["title"] += " (E-089 attribution check)"
print(json.dumps(d, indent=2, ensure_ascii=False))
```
