# Coherent Biblical Ontology: first editorial IOMR model

**Review candidate, not approved or integrated.** This is an SCL consumer scoped to the second-edition book and its research, review and edition workflow. It does not change the manuscript, decide the ontology, govern the whole Relational Substrate research programme, or replace the repository-root consumer proposed in [PR #20](https://github.com/gellsmore-svg/Relational-Substrate/pull/20). The author still owns the book's claims. Appendix E remains the book's ontological status register; this model governs how revisions should preserve or explicitly change it.

- [Evidence index](evidence.md): author directions, manuscript, concept and production records, research, reviews, open decisions and tier provenance. It pins [book PR #22](https://github.com/gellsmore-svg/Relational-Substrate/pull/22) at `b90d88ca6df47b6715f2c8ddf0d75eb996c410f4`, including the initial Chapter 1 and 5 decompression. Later changes need a new checked source pin.
- [Claim checks](claim-checks.md): a small index of drift-prone statements and a worked review on the current book PR.
- [SCL proposal](.scl/proposals/proposal-dff7b98fc20800183c4004d0.json): 3 intents, 6 outcomes, 6 interaction models, 32 requirements, 5 policies, supporting project/participants, and 8 proposed open questions mapped to all 17 items in the 2.8.2 author-decision register. The SCL records specify the workflow; they are not scholarly findings. Individual proposition statuses remain in the manuscript and its review record.

| Intent | Visible results |
| --- | --- |
| Present a coherent Scripture-first ontology | Scripture remains the foundational authority; stable terminology, ontological boundaries and claim status survive revision. |
| Make ontological inquiry accountable | A symmetrical comparison and traceable, bounded evidence are inspectable, including adverse findings. |
| Transfer understanding without meaning drift | Decompression can be reviewed separately from substantive changes; editions name their actual source revision; author decisions and open questions stay visible. |

## 6 December author-direction increment

[Author direction](author-direction-2026-12-06.md) records the conversation as a review synthesis. The revised pending proposal strengthens Scripture's foundational authority, constructive purpose, bidirectional disciplined confidence, assumption hygiene, disciplinary interfaces, global coherence, terminology, reader understanding, attribution and protected uncertainty. It adds 11 requirements and one policy, and revises existing records in place. Appendix E remains the pinned ontology/status reference; a comprehensive structured claim catalogue and the SCL metamodel extensions are deferred to separate reviewed work.

The earlier zero-finding SCL validation applied to the original proposal only. This increment has been checked for unique identities, existing link endpoints, acceptance fields and evidence anchors, but **requires a fresh SCL service validation** and trusted reviewer approval. The canonical arrays and existing declared evidence source are unchanged.

## Validate and review locally

With SCL installed at [commit `739ce93`](https://github.com/gellsmore-svg/SCL/commit/739ce93db531e84b4692f6a4f5455c427917cdd5), run from the repository root:

```sh
scl --root books/v2/iomr api get_context --json '{}'
scl --root books/v2/iomr api validate_proposal --json '{"proposal_id":"proposal-dff7b98fc20800183c4004d0"}'
```

Inspect `data.validation_status` and `data.validation_findings`. A normal `validate_model` only checks the empty initial graph, not the proposed content. Review the proposal without approving it. If adopted later, use SCL's trusted detached-signature review and integration workflow. Do not edit the canonical arrays by hand. Structural validation does not verify every source statement, settle the ontology, or certify the manuscript.

## Use it on the decompressed edition

Pin the source and target revisions. For a changed section, list the affected claim, its source/status and whether the change is an explanation, evidence correction, changed inference or ontology decision. Read the rewritten argument in sequence, then compare the before/after claim for scope, certainty, not just vocabulary. Add an explicit author decision for a substantive change; don't resolve open questions by editing prose. Record which chapters were actually read, and separately verify Appendix E, glossary, source list, concept graph and generated editions where affected. Keep shorter tiers tied to their real source revision. No word-count target for the full edition.
