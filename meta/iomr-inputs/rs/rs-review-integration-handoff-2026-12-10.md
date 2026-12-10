# RS review assembly and integration handoff

The 486-operation candidate can now be produced from the four pinned review inputs using [assemble-rs-review.py](assemble-rs-review.py). It includes all 13 Appendix E.10 questions, the December 10 author direction, absence calibration, and the chapter 12–15 coverage work. It does not include every assertion in the manuscript: the coverage index is a map for that remaining review. The Six Degrees, stochastic-flow and reader-transfer notes are review inputs, not silently added constraints.

## Reproduce the snapshot

From this review branch, use the pinned SCL checkout indicated in the script:

```sh
PYTHONPATH=/path/to/SCL/src/tooling python meta/iomr-inputs/rs/assemble-rs-review.py > /tmp/rs-review.json
```

This reads the project for foundation scope and refuses any input blob drift. It does not submit or apply the proposal. On review checkpoint `31aff971d3617469920ff014a3bcbcda1711903c`, two assemblies were byte-identical at SHA-256 `868b860e05990909419ec9621b9f067736afa969df282af312ae5686587c0b12`. A one-byte whitespace change in an overlay was refused without emitting a proposal.

Validation against the unchanged schema returned `projection.missing`. Materialising the author source from [PR #27's exact revision](https://github.com/gellsmore-svg/Relational-Substrate/blob/8a884998cc3ff71b0582d8e4a63ea0ce73150fd7/meta/iomr-inputs/rs/author-truth-reality-clarification-2026-12-10.md) and supplying only the shipped projection in an isolated copy gave zero structural findings, approval not verified (revision `20833d3a7a623099bbcf59ddbbdae8c697a4492e289b20375d1b79481af6bfff`). This rehearsal is not a supported live migration.

## What can move independently, and what cannot

- **Can move now:** run reviewer comparisons against the pinned worked examples, check chapter claims against stated scopes, and settle editorial wording separately from epistemic adoption. Use RS [#25](https://github.com/gellsmore-svg/Relational-Substrate/pull/25) and [#26](https://github.com/gellsmore-svg/Relational-Substrate/pull/26) as separate evidence, not whole-branch auto-merges. The 447-operation #25 rehearsal is a different artifact from this assembly.
- **Blocks live validation:** SCL [#100](https://github.com/gellsmore-svg/SCL/pull/100) at `ea52280cd13070aa25b0e0ddd3846ead9b3b0792` still reports refusing the compatible book pin; a match of the currently displayed content is not proof of compatible pin semantics. The three exact pins must also retain their distinct history. See [independent review #102](https://github.com/gellsmore-svg/SCL/pull/102).
- **Reviewable next change:** capture a read-only before/after comparison of all four pins (including completeness, historical resolution, and the applicable compatibility relation), with an adversarial case where the digests change alongside a real semantic change. Prefer preserving the pins if equivalence can actually be demonstrated. If that cannot be established, present any re-pin as a separate explicit owner decision, not a workaround. Do not replace the project's customised metamodel wholesale, rewrite existing receipts, switch pin modes, or treat a scratch result as approval. Once an approved migration exists, re-derive foundation scope on that base and submit a fresh unapproved candidate.
