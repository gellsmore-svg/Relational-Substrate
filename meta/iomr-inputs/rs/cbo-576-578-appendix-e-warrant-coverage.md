# Appendix E: coverage of the register is not coverage of its grounds

Both exact previews match all 168 numbered rows of the [2.8.2 Appendix E register](https://github.com/gellsmore-svg/Relational-Substrate/blob/d2084057006cc8cea61c244f848b9e74996c8a9a/books/v2/manuscript/21-appendix-e-ontology.md#L63-L236), with 169 matched records. The row at L79 still splits into a model result and a hypothesis about created order. This audit counts records that actually carry separately cited grounds in the resulting preview, not just operations that add propositions.

| Record type | Matched records | Normal 576 with separately cited grounds | Optional 578 with separately cited grounds |
| --- | ---: | ---: | ---: |
| Definition | 20 | 0 | 0 |
| Hypothesis | 27 | 4 | 4 |
| Inference | 42 | 0 | 0 |
| Observation | 16 | 6 | 6 |
| Premise | 48 | 2 | 7 |
| Unknown | 16 | 0 | 0 |
| Total | 169 | 12 | 17 |

A record counts if it has at least one typed, non-unresolved warrant with a nonempty grounds list. Compatibility counts but does not establish identity, mechanism or truth. Four normal and six optional grounded records also carry an unresolved warrant for a separate part of their claim. A zero is not an assessment of a claim’s strength, a test of doctrine, or an instruction to assign a warrant to every definition or open question. Some grounds may be discussed in the manuscript or connected elsewhere in the graph; this check does not follow edges or count prose as a separately mapped warrant.

The five additions counted in 578 are E-003, E-005, E-124, E-125 and E-131. They are all scoped scriptural grounds, not independent experimental evidence. In particular, the broader account of personhood in E-003 and the mechanism of freedom in E-124 are not established by the passages used there. E-101 only changes attribution, and the PR #30 amendment does not add a separately grounded Appendix E row.

**Recommended next source check:** start with E-089 rather than equating all 42 inferences with one missing-evidence backlog. Test the model’s four cross-category relations against worked examples: the optical result may illustrate a structural analogy, but cannot stand in for designed representation or numerical identity; the latter two need their own stated grounds or a clear boundary. Keep E-061’s designed-representation claim as the author’s premise and E-076’s Creator–creature distinction separate. The Chapter 3 author decision, independent reader evaluation and governed projection repair remain distinct from this audit.

## Reproduce

Assemble the [normal replay](cbo-current-review-entry-point.md) with `--checkpoint 576` (SHA-256 `f0d3de7cf53b1f0a3572f4eb2d2d58ce0d85c43d388a30c0878b13dca7f6bb04`), then generate the [optional replay](assemble-cbo-optional-review.py) (SHA-256 `ab25f518206d6b9c1ea1962135a65087c0c8377a4ea5428bf63b77bbf46f2010`). Use SCL `5823304`, RS `3bc70fe` and the previously documented exact, disposable projection repair. Page the preview’s affected records, keeping Proposition records whose evidence or attribution cites an exact numbered register row in the [source capture](appendix-e-main-source.md). Join by `source_line` in [the register extract](appendix-e-main-register.json), deduplicate per row by record ID and group by the preview’s epistemic statement type. Later Appendix E question and historical sections are outside this tally.

Both previews were structurally valid with no findings and no approval. Neither proposal nor projection repair was applied; the manuscript is unchanged.
