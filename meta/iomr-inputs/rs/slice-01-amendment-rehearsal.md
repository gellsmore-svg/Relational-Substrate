# Slice 1 amendment rehearsal

Tested the 435-operation baseline plus the source-pin, existing-identity and Slice 1 overlays together on an archive of follow-up commit `96615b8abcb1aac5e72f4124de5442dbe6f19a3f`. SCL: `596e51f` (then-current main). Final input: 442 operations, including 77 explicit foundation-scope markers. No approval, merge, metamodel change or book edit performed.

| Base | SCL result |
| --- | --- |
| Exact follow-up revision, no schema repair | Invalid: `projection.missing`. The repo's custom schema has no usable semantic projection. Proposed source/identity/intent changes do not bypass it. |
| Disposable copy with only the shipped 2.1.0 `semantic_projection` added | Valid, zero findings, approval not verified. Proposal `proposal-ab40548a82a5d296f0f9c93e`, proposal revision `7cf8587b1bd93e71f98f2357aebf95f08a162a49ac4a2badbc71c92a9958554c`. |

Assembly: replace the five source refs; replace the five duplicate adds with six existing-record evidence appends; retarget the Creator requirement; update the three Slice 1 records without changing IDs and append the six scoped dependencies. Existing epistemic warrants are preserved. This validates the assembled shape under the repaired metamodel; it does not prove the claims, decide what evidence strengthens them, or run a paired reasoning evaluation. Do not adopt the repaired schema from this rehearsal or imply the current branch can commit the proposal as-is.
