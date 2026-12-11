# CBO integration after the M2.7 merges

Tested the exact merged [RS #28](https://github.com/gellsmore-svg/Relational-Substrate/pull/28) main `3bc70fe688015cd3dfc59dfd01a1dedaf28da625` with [SCL #103](https://github.com/gellsmore-svg/SCL/pull/103) main `582330474192f9e8fc53a819bc0105fd175cc2cb`, against the [508-operation checkpoint](./cbo-review-508-handoff.md). This changes the previous technical blocker: the **governed projection-only patch now plans and previews successfully** on the exact RS main. No live changes or approvals were made.

## Two separate proposals, two checks

1. **Projection only.** The public planner returned an `amend_metamodel` candidate, no findings, and `writes=false`. Preview returned `valid`, reviewer required, and `approval_verified=false`. The original SHA-256 is `49664fe1bcedb5760a908da4e293c3bed2f4b98ff22552dbb8ce6c3cebe8c0b5`; proposed SHA-256 `15944da87a365ca4689f3d2f08c9d57564fe61445ece98406e403806f64fed5d`. Scope: `foundation-relational-substrate`. Candidate model revision `ec45a60e73f1ca622b330fe9b6046d97712ecdba4ebc86e851aa2d96540e735e`. Book, delivery, research and verification all returned `revision.partial` before and after, with visible payloads equal apart from identity/local-revision bookkeeping. This does **not** restore historical pin resolution or establish full historical equivalence.
2. **Book model.** On a disposable main checkout, the exact planned schema bytes plus the three missing pinned source files allowed the same 508 operations to validate with zero findings and approval false (proposal revision `215fb47168f94645bcae94f39bb94516d3f50a2823c665e957036d6b59fcc2a1`). No authority was simulated for this preview. Main alone does not yet contain these paths; their pinned snapshots are:
   - `meta/iomr-inputs/rs/tcr-optical-warrant-pilot.md` at `ce12974493e4f081ea887f13c73805872933b430`
   - `meta/iomr-inputs/rs/b2-b3-comparative-warrant-review.md` at `c78c19b05ce8b4e5c00cc6c48e489ac7707fe4ee`
   - `meta/iomr-inputs/rs/coherence-factor-admission-worked-review.md` at `3fff6b291ebdbcb38132869c4053ff3ceae8cff6`

## Do not append both model proposals

M2.7's 453-operation review is not the applied model and is not interchangeable with the follow-up. Comparing by operation and entity/question identity, there are 445 shared operations: 421 byte-equivalent as JSON objects when only the foundation-scope flag is ignored, and 24 changed shared operations. Eight identities occur only in the M2.7 packet, including overlapping wording for existing open questions, the truth/reality terminology and the accessible/inaccessible premise. Those are not all genuinely new requirements.

Reconcile into one model proposal before submitting it; do not wholesale merge its review artifacts or drop the historical findings because another branch expresses the foundation differently. Start with the five M2.7 truth/reality propositions and the two question-identity overlaps (fossil chronology and engineering versus observed organisational novelty); then check the changed intent, outcome and process wording against the already-merged author clarification. The technical projection-only amendment stays separately reviewable. The manuscript and canonical model remain unchanged.
