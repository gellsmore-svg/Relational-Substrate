# Foundation input: service validation and author decision register (M1)

9 December 2026. This responds to the AUTHOR FOUNDATION REVIEW in
[BUILD-NEXT.md](../../../BUILD-NEXT.md), item 3, and to M1 items (3) and
(4). It is review material for the author. It is not a proposal to commit
and not an approval of anything.

- **Not changed:** the author's input
  (`unified-foundation-review-input.json`), the historical rehearsals,
  canonical arrays, pins, receipts, the trust root and the manuscript.
- **Raw results:** [m1-foundation-validation.json](m1-foundation-validation.json)

## What was run

- **Service:** SCL `a84347d`, which contains the reviewed `13f11014`.
- **Base:** a disposable archive of PR #24 at `344f353`. The only change to
  it was copying `semantic_projection` verbatim from the shipped
  `iomr-evolved-2.1.0.json`. Without that section the service refuses the
  model (`projection.missing`). This is migration option A below.
- **Run:** the author-directed input (408 operations) went through
  `propose_change`, `validate_proposal`, `preview_change` and
  `get_intent_coverage`.

| Item | Value |
| --- | --- |
| Isolated base revision | `7bedba8704da8e7fdd090a94de56ccad04533b7bf0c5836458147baa2ac14fec` |
| Proposal revision (validation copy) | `c5a7ac103a7ba2c09f5ed4f0d77c022bc053612ea8a0d3c6d55a03daf2a12354` |
| Candidate revision | `a31a1c67860af9f260257f0f5505aa4224124c55edc556e909606b7100726d35` |
| Approval payload digest | `2bd71b23e5ea6181846a793043469faf85032b90c3d1c750f943905cdbaf7e98` |
| Result | **Valid, 0 findings.** 408 changes, 254 records affected, nothing destructive, `approval_verified: false` |
| Coverage | All 9 intents traceable, 0 cycles. Nothing is product-ready, because records are uncommitted and 30 open-question blockers remain |

**The input needed one kind of change in the validation copy.** As
written, the service refuses it with `foundation.implicit`: a change that
adds a foundation record, or a relationship into or out of one, must
declare `foundation_change: true`. That declaration states that the change
touches the foundation; it does not approve anything. The validation copy
needed the flag on **58 of the 408 changes**, listed under
`foundation_change_flags_needed` in the JSON. The author's input file was
left unchanged. Adding these flags to it is decision D1.

## The trust root (`semantic_projection`): two options, neither applied

PR #24's `metamodel.json` contains no RS-specific content. It is an older
snapshot of 2.1.0. Compared with the schema SCL now ships, it lacks
`semantic_projection`, `federation`, `contributes_to` and
`temporal_semantics`, and three text entries differ:

| Entry | PR #24 | Shipped 2.1.0 |
| --- | --- | --- |
| `relationships.references` | Realisation → Foundation, *with pin.revision and pin.compatibility* | Realisation → Foundation *by stable logical identity; no required pin*; time selected by context |
| `relationships.refines` | same type → same type | adds an acyclic multi-parent graph for Intents with no fixed depth |
| `compatibility.note` | additive note | chronology-first candidate note |

**All four `references` links in the canonical RS model carry pins.** So
the two options differ in meaning, not only in wording:

- **A. Add only `semantic_projection`.** This keeps the pins meaningful
  under RS's own contract and is what this validation used. It is the
  minimal lossless change.
- **B. Adopt the shipped 2.1.0.** This changes the meaning of the four
  pinned references and would need an explicit mapping for them. The
  governing direction forbids rewriting existing pins automatically.

**Neither option has a governed route yet.** SCL's `migrate_metamodel`
refuses any metamodel that differs from the shipped version of its current
schema ("a customised metamodel needs a designed migration"). A direct edit
to the trust root would be rejected by the trusted transition as unsigned.
The missing generic SCL capability is a reviewed metamodel patch with
trusted replay. That belongs in a separate SCL change, as the governing
direction says. It has not been built or proposed here.

## Reconciliation candidates (for the author; none applied)

### Primary intent

`intent-shared` refines into `intent-rs-coherence-inquiry`, as do the
book, research and three CBO intents. So there is a single semantic
primary, not competing roots.

`intent-delivery` and `intent-verification` remain separate roots, with no
refinement into the primary. Whether they are realisations under it is
decision D3.

### The six existing propositions and the intake

The intake adds one Proposition per Appendix E row without reusing
existing identities. Each existing proposition has a closely matching
intake row. The match scores below measure shared words only, not meaning.

| Existing | Closest intake row (score) | Note |
| --- | --- | --- |
| `proposition-created-world` | `proposition-cbo-e-001` (1.00) | Same wording |
| `proposition-runtime-order` | `proposition-cbo-e-063` (0.91) | |
| `proposition-relational-primacy` | `proposition-cbo-e-012` (0.83) | |
| `proposition-admissibility` | `proposition-cbo-e-015` (0.83) | |
| `proposition-admissibility-created` | `proposition-cbo-e-015` (0.71) | Same wording as `proposition-admissibility`, so an identity question already exists in the canonical model |
| `proposition-coherence-not-truth` | `proposition-cbo-e-060` (0.67) | Its description ("A coherent account is thereby true") reads as the rejected claim. Check its status and attribution with the row |

The nine new `requirement-rs-*` foundational requirements overlap little
with the 37 older requirements. The one weak candidate is
`requirement-rs-shared-scope` with `requirement-research-local`, at 0.18.

## Source coverage and omissions

All six source aliases cited by the input resolve to files present at
`344f353`, across 195 distinct evidence citations:

| Alias | Citations |
| --- | ---: |
| `cbo-main-e` | 168 |
| `cbo` | 54 |
| `author-20261206` | 25 |
| `rs-scope-20261206` | 18 |
| `author-foundation-20261209` | 15 |
| `history-rs` | 10 |

**Omissions to keep visible:**

- `history-rs` and `rs-scope-20261206` give descriptive references rather
  than commits.
- `historical-constraints.md` is a paraphrased synthesis. The original
  research conversations are not in the repository, so they are recorded
  as a gap, and nothing has been reconstructed from them.
- The darkness/absence-of-light claim has no mapped Scripture or
  historical precedent, as the author's direction notes.
- No Scripture or interpretive grounds are mapped yet for the
  Creator/creation requirement candidate.

## Author decision register

| ID | Decision | Options / evidence |
| --- | --- | --- |
| D1 | Add `foundation_change: true` to the 58 listed changes in the input? | The service requires it. It declares scope and does not approve |
| D2 | Trust root: option A (projection only, pins kept), or option B (shipped 2.1.0 with an explicit pin mapping)? | Section above. Either needs a governed SCL capability first |
| D3 | Do `intent-delivery` and `intent-verification` refine the primary intent, or stay independent? | Coverage above |
| D4 | For each of the six existing propositions: keep the existing identity and link the intake row to it, supersede it with the intake row, or keep both as distinct claims? | Table above |
| D5 | `proposition-admissibility` and `proposition-admissibility-created` have the same wording. One identity, or two scoped claims? | Canonical model |
| D6 | The Creator/creation requirement candidate: which Scripture and interpretive grounds should it cite before it is claimed? | Author direction, "Scripture and interpretation" |
| D7 | Should the 22 v2.8.2 rows enter as adopted positions under the 9 December source-authority decision, or as attributed rows pending review? | `author-authority-decision-2026-12-09.md` |

## Not done in this pass

- **The bounded-proof, constructive-immersion, dissonance, no-change and
  traceable-refinement demonstrations with paired AI failure cases.** These
  are cognitive evaluations and need the author's review of the foundation
  first.
- **An M1 acceptance case on an RS slice.** It is only permitted after
  basic integration, and the trust root blocks that.
- **The comparison of `main` with PRs #20, #23 and #24, row by row.** The
  intake already carries the 168 `main` rows (`d208405`) with their exact
  source lines. A diff against each PR's manuscript was not produced here.
- **Changes to the 37 pending capture proposals.** None were made.
