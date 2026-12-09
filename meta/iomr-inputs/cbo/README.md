# Relational Substrate / CBO integration candidate

This is the root-scoped continuation of the book model from [PR #23](https://github.com/gellsmore-svg/Relational-Substrate/pull/23), pinned at [3b6b384](https://github.com/gellsmore-svg/Relational-Substrate/commit/3b6b384ec2e9e38b81ed2ef75781f9efd8e0bc1a). It preserves its 32 requirements and adds one shared-scope requirement, a foundational project/intent/outcome/interaction, and scoped links from 12 common constraints to shared inquiry. The book's original claim checks remain in PR #23; its evidence inputs are captured here as versioned review snapshots. The root scope taxonomy is provisional, expressed with the existing metamodel; no SCL code or manuscript is changed.

Proposal: [proposal-c517a51de7b1868b980621f2](../../../.scl/proposals/proposal-c517a51de7b1868b980621f2.json). It targets the existing root revision `05219008f0bea9be22c9c38d03de0c122773d6654752d1801d9d1275820edd6f`. This proposal, the root source-capture proposals, and the old book proposal are not independent approved models; the latter is a historical source of this candidate. Source capture proposals remain separate and may require rebase after any commit. The base revision hash and draft identities, endpoints, acceptance, measures and source anchors have been checked; actual SCL service validation and the trusted reviewer signature are still required. No hand-editing of canonical arrays or fabrication of a receipt.

With SCL installed at `739ce93`, from the root of the branch:

```sh
scl --root . api validate_proposal --json '{"proposal_id":"proposal-c517a51de7b1868b980621f2"}'
```

Inspect `data.validation_status`, then use the documented preview, external reviewer signature, approval and commit workflow. If the root revision has changed, rebase the proposal through SCL and revalidate before requesting approval. Do not approve or independently integrate the book-scoped copy as another authority.
