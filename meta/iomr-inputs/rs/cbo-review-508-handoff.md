# CBO model: 508-operation review handoff

Unapproved proposal, not a manuscript revision. PR #24 remains the merged intake baseline. CBO 2.8.2 remains the starting authority for the book's stated positions; earlier versions and the 186 historical entries retain provenance, not automatic adoption.

**Review in this order:** Start with the [worked optical example](./coherence-factor-admission-worked-review.md): recoverable information does not establish continuity of the original individual. Then [B1→B2](./first-grounded-chain-b1-b2.md): laboratory novelty changes the assessment of organisational reach without establishing whole-agent origination. Then [B2→B3](./b2-b3-comparative-warrant-review.md): distinguish observable function and neural predictions from subjective experience, personal standing and origination. The draft includes all four E.12 and thirteen E.10 questions; all 22 manuscript files have been indexed, not exhaustively grounded.

From the review checkout with SCL pinned at `b771e31fc4d9da619f1bdb3c08bb36d9865165be`:

```sh
PYTHONPATH=/path/to/SCL/src/tooling python meta/iomr-inputs/rs/assemble-cbo-current-review.py --checkpoint 508 > /tmp/cbo-review.json
```

Expected SHA-256: `f5f9505e4f2db1e2a89d14d5033e78f93febf92314dc540b82eedbe114ce6b78`. Repeated runs matched; a changed overlay was refused. The earlier 499-operation checkpoint remains byte-identical without the flag.

The exact payload passed on a disposable copy with the shipped 2.1.0 projection and the pinned author source from PR #27; structural findings zero, approval false (revision `9ffd5dbc5568c49c9661fcd6a6aaac9f3af2423810fb22dc789df867eb1ffd13`). The unmodified model returned `projection.missing` (revision `6e5885712d27f04ece2fc546122369e5d6484f83c3c352bc94b217d42beb61a6`). No proposal applied. The live issue is the [governed SCL compatibility path](https://github.com/gellsmore-svg/SCL/pull/100), not a reason to copy the test repair into the live model. Semantic counterexamples remain staged but not independently run.
