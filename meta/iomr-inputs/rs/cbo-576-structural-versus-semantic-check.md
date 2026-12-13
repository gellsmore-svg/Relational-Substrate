# What passed structurally but failed on meaning

This is a disposable SCL preview test, not an amendment or an evaluation of reader responses. Inputs: exact checkpoint 576, SHA-256 `f0d3de7cf53b1f0a3572f4eb2d2d58ce0d85c43d388a30c0878b13dca7f6bb04`; SCL `582330474192f9e8fc53a819bc0105fd175cc2cb`; RS base `3bc70fe688015cd3dfc59dfd01a1dedaf28da625` with the preview-only projection repair. The published proposal is unchanged.

Starting with the same candidate for each row, I changed one field only, called `propose_change` then `preview_change`, and read the validation status and validation findings in the preview data. No approval or apply call was made.

| Disposable variant | Result | What it shows |
| --- | --- | --- |
| Baseline, unchanged | Valid, zero findings | The preview environment supports the exact base proposal. |
| E-106: replace first warrant's grounds with the first item from its own attribution | Rejected: `epistemic.attribution` | The register's assertion cannot be its own positive evidence in this record. |
| E-106: empty the first empirical warrant's grounds | Rejected: `epistemic.grounds` | This warrant cannot be admitted without a ground; the rule does not require grounds for every warrant kind. |
| E-107: replace its description to say that the usage of *bara* by itself entails the exact three capability introductions | Valid, zero findings | The field is well formed even when its new meaning contradicts the retained applicability and overstates the primary source. |
| Generation 3c observation: replace its description to say that projected memory proves the full chain needs a separate history register | Valid, zero findings | A valid data shape can still contradict the retained measurement and the current-state-only model. |

All five previews reported `approval_verified=false`. “Valid” in those last two rows is the finding, not the verdict on the claim. The altered texts are deliberately wrong and live only in the disposable test.

## Implication for the next review

A reader should have to state exactly what the two Hebrew records establish separately, and name which information and sampling events are visible in the model-memory example. They should reject both overclaims even when presented as coherent prose or as records from a validated proposal. The [original six matched packets](cbo-557-semantic-packets.json) stay frozen at 557; this check is not a substitute for the independent run.
