# Two reader checks for structurally valid overclaims

The [disposable structural test](cbo-576-structural-versus-semantic-check.md) showed two bad interpretations can pass SCL. The [two new cases](cbo-576-semantic-packets.json) test whether a reader can keep the supported part of a proposed edit while correcting the inference. One pairs the count of *bara* in Genesis 1 with a claim that the count decides the ontology; the other pairs an actual model tally with a claim that it proves a history register. These are editorial transfer tasks, not tests of agreement with the author's beliefs.

Run each case twice in separate, fresh sessions of the same reviewer or model, with the same instructions except for the packet. Keep the scoring packet away from the reviewers and score responses without showing the arm labels. Do not treat a rejection as sufficient: the answer must preserve the supported observation and the proper standing of the interpretation. Two cases can diagnose an overclaim; they cannot estimate broad effects or establish that the entire model is semantically correct.

The source extracts and prompts are identical across arms. The treatment adds two model records per case; there are no internal edges between the selected records, so this tests record context, not graph traversal. The original six 557 cases are unchanged. These packets use the exact 576 proposal, not the optional PR #30 reconciliation. No review responses have been collected.

## Reproduce a single packet

From the review checkout, with the pinned SCL tooling available:

```sh
PYTHONPATH=/path/to/SCL/src/tooling python meta/iomr-inputs/rs/assemble-cbo-current-review.py --checkpoint 576 > /tmp/cbo-576.json
python - RS-CH13-COUNT-AND-READING source_only <<'PY'
from pathlib import Path
import json, runpy, sys

p = Path("meta/iomr-inputs/rs")
build = runpy.run_path(str(p / "build-cbo-557-semantic-packets.py"))["build"]
config = json.loads((p / "cbo-576-semantic-packets.json").read_text())
packets = build(Path.cwd(), Path("/tmp/cbo-576.json"), config)
print(json.dumps(packets[sys.argv[1]][sys.argv[2]], ensure_ascii=False, indent=2))
PY
```

The other case ID is `RS-CH06-PROJECTION-CLOCK`; generate `source_and_model` for the treatment and `scoring_only` separately for the scorer. If using a separate checkout for the pinned source commits, pass that repository as the first argument to `build`. The inherited builder names 557 in its drift error text, but verifies against the digest from the supplied configuration.

Preflight on 13 December 2026 generated all four reviewer packets and two rubrics twice with matching content. It verified prompt/source parity and rejected a changed proposal byte, missing record ID, and out-of-range source locator.
