# Slice 1: governed integration gate

**Review can proceed now.** Use the assembled candidate and paired cases without changing the Relational Substrate trust root. The candidate passed in a repaired test copy; that is not permission or a capability to update the live model.

**What blocks live validation:** The current custom RS 2.1.0 metamodel has no `semantic_projection`. The governed migration introduced in [SCL #94](https://github.com/gellsmore-svg/SCL/pull/94) explicitly refuses custom metamodels, including this case. The existing [SCL consumer proving issue #39](https://github.com/gellsmore-svg/SCL/issues/39) is relevant; don't file a duplicate or assume its status proves support.

**Recommended path, when ready for integration:** Build or locate a governed projection-only transition that can be replayed and checked from the trusted base. Keep the current RS reference semantics. Do not adopt the shipped schema wholesale unless someone explicitly reviews the meaning of the four existing pinned realisation references.

Acceptance for the transition:
1. Run against the exact current RS base and show the only schema delta is the intended projection, with stable model ID and references.
2. Trusted replay validates the authorised change and rejects an unreviewed hand-edit. Prior revisions and receipts still resolve; all four existing pins retain meaning.
3. Rebase the assembled RS proposal on the migrated revision and repeat SCL validation. Do not reuse the rehearsal's approval digest.
4. Promote the proposal only after separate semantic review. No change to CBO 2.8.2 is implied.

This is a review handoff, not a change to SCL or an instruction to weaken signed transitions.
