# CBO and Relational Substrate model review: 11 December checkpoint

**This is an unapproved model proposal, not a manuscript revision.** CBO 2.8.2 at `d2084057006cc8cea61c244f848b9e74996c8a9a` remains the starting authority for the book's stated positions. Earlier editions remain historical. The [486-operation checkpoint](./rs-review-integration-handoff-2026-12-10.md) remains reproducible in its own right.

## Replay

Run from an RS review checkout containing this checkpoint, with SCL source pinned at `b771e31fc4d9da619f1bdb3c08bb36d9865165be`:

```sh
PYTHONPATH=/path/to/SCL/src/tooling python meta/iomr-inputs/rs/assemble-cbo-current-review.py > /tmp/cbo-review.json
```

This reads pinned inputs and emits a proposal to stdout. It does not apply, approve, change a pin, or run semantic evaluations. Expected SHA-256: `2df1e5b7683768f3633bbfca5dddab3bf64f7fc4216ca944a03a1b0fe7fdb493`. The two repeated runs and the replay from the test copy emitted byte-identical output. Changing a pinned input by one byte caused a non-zero exit and empty stdout.

| Step | Operations | Review contribution |
| --- | ---: | --- |
| Earlier review checkpoint | 486 | Foundation, sources and open questions, temporal and personal distinctions, absence and warrant |
| Chapter 2/10 | 491 | Distinct layers of knowing; independent grounds, not duplicated reports |
| Appendix B | 496 | Scope of negative technical results; designed carriers versus spontaneous carrier and lineage origination |
| Appendix E.12 | 499 | Four exact question routes, no duplicate; 25 unique question operations overall |

## Verified boundary

The exact emitted proposal was checked through SCL's proposal and validation services twice. The unmodified model refused it with `projection.missing` (revision `55a0ca4ff4005e6658cd1b7d8554e4ae24e93292cd31ffb71b4a4665ef1e6c25`). A disposable copy with only the shipped 2.1.0 semantic projection supplied was structurally valid with zero findings (revision `042801a873a5f9a7e20b4107aea24541ab8cdd4047f3e5cef21badf8d059d558`). Both returned `approval_verified=false`. No proposal was applied to the live model.

For the replay on a disposable copy, materialise the author-context source in [PR #27](https://github.com/gellsmore-svg/Relational-Substrate/pull/27) from exact commit `8a884998cc3ff71b0582d8e4a63ea0ce73150fd7`; the proposal treats it as attributed clarification, not a signed approval. The assembler itself does not require it.

Live integration still needs the compatible, governed book metamodel path under [SCL #100](https://github.com/gellsmore-svg/SCL/pull/100). Do not copy the test projection into the live repository as a substitute. Semantic review can continue separately: review the comparative B1→B2 and B2→B3 grounds, assess when a factor actually constrains alternatives, and run the staged counterexamples. An indexed manuscript is not a fully grounded model; a test-copy pass is not semantic acceptance.
