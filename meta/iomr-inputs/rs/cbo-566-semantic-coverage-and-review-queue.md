# What the review draft can answer, and what it still owes

This revisits the [initial semantic audit](whole-model-semantic-review.md) against the exact 566-operation replay. The book’s stated positions still start from CBO 2.8.2. The historical crosswalk is evidence of what was discussed, not an alternative authority or a list of automatically adopted constraints.

| Comparable check | 435-operation input | 566-operation input |
| --- | ---: | ---: |
| Proposed proposition additions | 181 | 194 |
| Proposed propositions touched by an explicit proposal edge | 13 | 59 |
| Proposed propositions with at least one typed, non-unresolved warrant citing grounds | 0 | 11 |
| Proposed question additions | 8 | 26 |

These are counts of the **proposal operations**, not of the merged repository graph. An edge routes reasoning; it does not prove the claim at either end. A sourced warrant can be narrow, and four of the eleven propositions also retain a separate unresolved warrant. The other propositions include definitions, premises and questions; they are not one backlog of missing scientific evidence. This count does not grade the author’s premises or lower their standing. Appendix E row coverage is checked separately against the preview, including rows mapped to established records rather than added under new numbers.

## The highest-value work remaining

| Route | What to do next | Mistake to prevent |
| --- | --- | --- |
| **Author discussion, when resumed** | Review the wording of the second route in Chapter 3 against the actual A/B/C comparison. The comparison can conditionally prefer the B family; the author’s theological premise and the unresolved physical mechanism are separate. | Advancing a rival from open to excluded by treating the same conclusion as independently established. |
| **Source work, no author decision needed** | Check E-106’s Hebrew occurrence claim against an original-language source: distinguish the five occurrences across the three specified verses from claims about the semantic range of *bara*, and both from the three-introduction reading. Check E-094 against Genesis 3 and Romans 8 before connecting the scriptural account of subjection to E-095’s particular reading of the realignment. | Treating the Appendix E sentence as independent warrant; reading a mechanism, timing detail or agency claim out of a lexical observation. |
| **Research, keep open** | On E-168, keep the positive result about organisational novelty separate from what a named rival predicts about an integrated animal repertoire. On E-098, leave the unresolved fossil chronology comparison visible rather than settling it with the dated sample comparison alone. | Turning an open question into either a proof or an editorial publication block. |
| **Independent evaluation** | Run the already-frozen [matched packets](cbo-557-semantic-packets.json) with the same passages in each arm and score specific inferences, not agreement with the book. Preserve the frozen baseline instead of silently replacing it with 566. | Counting a schema pass, fixture generation, or two readers using the same premises as independent confirmation. |
| **Technical integration** | The exact projection repair requires its own governed review, separately from author decisions. The live rehearsal and the disposable-copy validation are not interchangeable. | Interpreting structural success as model adoption, doctrinal approval or permission to alter the book. |

Method: reproduce `--checkpoint 566` with input SHA-256 `98b439bee4f532b25959becb9e5378e207ba154e5ce0c572e55afb5d8e55ca1d`. For each input, count `add_record` operations with type `Proposition`, then intersect those IDs with the endpoints of `add_relationship` operations. A typed-ground count requires a warrant with a non-empty grounds list and a kind other than unresolved. Question count is `add_question` operations. The 435 comparison file matches the initial review’s Git blob `51b85f85661d6fc1bd4c0f8985fac42ce6e56126`. This audit changes no proposal operation, book text or author decision.
