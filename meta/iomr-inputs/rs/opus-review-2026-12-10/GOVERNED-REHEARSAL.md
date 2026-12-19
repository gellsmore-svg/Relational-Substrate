# Slice 1: governed projection rehearsal with the actual SCL implementation

10 December 2026. Opus 5.5, independent rehearsal. It ran in a disposable
`git archive` of this branch at `97fe478627903a1e77ff773db97d14da41f93cf6`
using the actual SCL PR #100 head `48b9d740d44aeb97f4c12bf211d805348cd93b63`
(Codex's implementation, not a corrected copy). No canonical file, pin,
receipt or manuscript was touched, and no approval was recorded.

## Result: the governed planner refuses the actual RS model

| Step | Result |
| --- | --- |
| 1. Exact revisions | Model `d87884ca725bfaa345dd0376e09ef373e3beb95a7c692e2b1d24a81f005e6bcf`. Metamodel SHA-256 `49664fe1bcedb5760a908da4e293c3bed2f4b98ff22552dbb8ce6c3cebe8c0b5`. `validate_model`: `projection.missing` |
| 2. Planner | `plan_metamodel_migration` gives `projection_patch.change = null`. **`metamodel.pin_semantics` on `realisation-book`**: "Without the current projection, the model cannot establish that a compatible pin keeps the same comparison semantics. Review it separately." Nothing was written |
| 3. Proposed schema change, if allowed | Diagnostic only: base `49664fe1…` → candidate `15944da8…`, adding only `semantic_projection`. The foundation scope is `[foundation-relational-substrate]`. The candidate itself raises no findings |
| 4. The four pins | `realisation-book` is `compatible` (`b44a19a9…`). `realisation-research` (`d71d5498…`), `realisation-verification` and `realisation-delivery` (`b44a19a9…`) are `exact` |
| 5. Reference meaning | In a read-only diagnosis, **all four** pinned context views are identical in content (bodies, edges, pins, status and identifiers) and differ **only** in the projection-dependent `identity` and `local_revision` digests. Each has 4 local records |
| 6–10. Preview, approval, transition, replay, rebase, revalidation | **Not run.** There is no legitimate transition. The planner was not weakened and the trust root was not bypassed |

## Why the governed route cannot yet serve RS

There are two independent obstacles:

1. **The `compatible` pin on `realisation-book`.** The patch refuses every
   compatible pin by design, and PR #100's evidence anticipates this case.
2. **The three `exact` pins** would be refused next, even if the book pin
   were reviewed. `_check_pins` compares whole context views, including
   digests that SCL computes differently once a projection exists. See SCL
   PR #101, finding A1. The planner reports only the first refusal, which
   hides this.

**Technical compatibility versus semantic approval.** The evidence here
shows that the projection would not change the *content* of any pinned RS
context. That is technical evidence for the owner. It is not semantic
approval, it does not authorise re-baselining pin identities, and it does
not approve the assembled proposal.

## Owner-facing commands

**There is no genuine transition to run yet.** To reproduce the refusal
and the diagnosis from a clean archive:

```sh
git archive 97fe478 | tar -x -C /tmp/rs && cd <scl@48b9d74> && python -m venv v && v/bin/pip install -e ".[mcp,pq]"
PYTHONPATH=src/tooling v/bin/python <this-dir>/rs_rehearsal.py /tmp/rs-parent   # expects base/ inside
PYTHONPATH=src/tooling v/bin/python <this-dir>/rs_diagnose.py /tmp/rs            # read-only
```

**Decisions needed before any transition** (see SCL #101 A1):

- How to treat the book realisation's compatible pin: keep it, review its
  comparison semantics, or re-pin it as exact, which would be a meaning
  decision.
- Whether exact-pin identities may be re-baselined under the projection,
  given content-equality evidence.

After that, rerun this rehearsal. If the planner then returns a change,
the gate's steps are:

1. preview with the owner's identity;
2. `approve_change` and `commit_change` against base `d87884ca…`;
3. trusted replay;
4. `update_proposal` of the assembled 443-operation proposal onto the new
   revision, with fresh validation (never reusing the rehearsal's approval
   digest);
5. a separate semantic review before promotion.
