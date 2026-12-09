# RS governed migration review

The executable audit archives main and PRs #20, #23 and #24, then uses current
SCL to inspect the proving-ground migration in an isolated copy. The tracked
review branch's custom metamodel lacks semantic projection. Its exact model
revision is `6ea1ee51361a5ab81300d5e95b8a214f11e36fff7aa12d15399ef8cead965280`.
Current SCL classifies the repair as an exceptional reviewed trust-root change.
A governed migration cannot silently replace that customised schema.

The rehearsal restores projection only in the disposable copy, then uses the
service to preview removal of six redundant statement aliases. All six claim
descriptions survive exactly. The candidate validated at exact proposal
revision `6198ab7ab94c0b48b6660cfb0e4a037fa7a28970c7fcb35d5ce91dcaa93fe767`
without approval. The existing review paths and historical chronology stay
available. The script records real Git heads and Appendix E byte digests.

Appendix E differs between main and both review sourcing groups. The author
must reconcile current wording and claim status before selecting a shared
source revision. Manuscript attribution can be preserved when grounds remain
unresolved. The rehearsal supplies no authorial warrant or approved
foundation revision.

```sh
python scripts/prove-scl-migration.py /path/to/SCL
cd constraint-lab
python -m pytest -q tests/test_engine.py
```

The 19 Constraint Lab engine tests passed. They establish model behaviors
within that lab and do not settle the author's warrant or adoption decisions.
