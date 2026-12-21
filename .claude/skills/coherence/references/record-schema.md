# Coherence — assessment record schema

A full investigation keeps one JSON record. `scripts/coherence_check.py`
validates it, applies the stopping rule, traces downstream impact and
reports cycles and correlated support. The record is what makes the
result inspectable; it is **not** evidence that any content is true.

Contents: 1. Top level · 2. Scores · 3. Premises · 4. Units · 5. Evidence ·
6. Relations and edge semantics · 7. Regions, global, verdict ·
8. Deferred register and assessment log · 9. Minimal example

---

## 1. Top level

```json
{
  "schema_version": "1.0",
  "inquiry": {
    "question": "Does H hold?",
    "target": "U1",
    "scope": "what is in scope",
    "out_of_scope": ["what is excluded"],
    "definitions": {"term": "meaning used here"}
  },
  "config": {"low_band_max": 1, "stability_tolerance": 1,
             "required_rounds": 3, "require_distinct_lenses": true},
  "premises": [],
  "units": [],
  "evidence": [],
  "relations": [],
  "regions": [],
  "global": {},
  "verdict": {},
  "deferred": [],
  "assessment_log": []
}
```

IDs must be unique across `premises`, `units`, `evidence`, `relations` and
`regions`. Recommended prefixes: `F` fixed premise, `D` definition, `B`
background, `A` assumption, `U` unit (dotted for children: `U1.2.1`),
`H` generated hypothesis/bridge (still a unit), `E` evidence, `R` relation,
`I` joint inference, `G` region, `X` deferred item.

## 2. Scores

A score is either a bare value or an object:

```json
{"score": 2, "why": "one-line justification", "conf": "high|med|low"}
```

`score` is an integer 0–5, `"?"` (unknown) or `"n/a"` (not applicable).
The validator warns when a non-`?` score has no `why`.

- **Reducibility** (on units): `RR`, `CP`, `SA`, `AB`, `UD` — all five required
  (use `"?"` if unassessed). Higher = more residual difficulty.
- **Coherence** (on units, relations, regions, global): `C`, `P`, `A`, `R`,
  `D`, `U`. Higher C/P/A/R/D = stronger; higher U = more unresolved.

Unit coherence lives under `"coherence": {"local": {...}}`; regions use
`"coherence": {...}` directly; global likewise.

## 3. Premises

```json
{"id": "F1", "text": "exact wording as given",
 "class": "fixed | definition | background | assumption",
 "designated_by": "user | source | analysis",
 "scope_notes": "qualifiers preserved verbatim"}
```

- `class: fixed` **requires** `designated_by: "user"` (only the invoking user
  can fix a premise) and a `scope_notes` field (may be `""`). The validator
  errors otherwise.
- `verdict.conditional_on` must list **exactly** the fixed premises — all of
  them and nothing else — and must be `[]` when there are none.
- A premise may also appear as a unit (with `premise_ref`) when it is itself
  decomposed or scored.

## 4. Units

```json
{
  "id": "U1.2",
  "parent": "U1",
  "original": "source wording (verbatim span)",
  "analytical": "precise restatement preserving quantifiers, negation, conditions",
  "type": "claim | definition | relationship | observation | interpretation | assumption | conclusion | hypothesis | bridge",
  "origin": "supplied | retrieved | recalled | inferred | generated",
  "premise_ref": "F1",
  "status": "open | decomposed | primitive | unresolved | deferred | resource_stopped | unstable | replaced",
  "reducibility": {"RR": {...}, "CP": {...}, "SA": {...}, "AB": {...}, "UD": {...}},
  "coherence": {"local": {"C": {...}, "P": {...}, "A": {...}, "R": {...}, "D": {...}, "U": {...}}},
  "history": [
    {"round": 1, "lens": "hidden_compound", "RR": 3, "note": "split into .1/.2"},
    {"round": 2, "lens": "missing_assumption", "RR": 1, "note": "assumption A2 recorded"}
  ],
  "history_reset_at": 0,
  "open_splits": [],
  "assumptions": ["A2"],
  "weight": {"criticality": 4, "alternative_support": [], "removal_effect": "H loses its only causal link"},
  "reconstruction_check": {"ok": true, "note": "children .1+.2 joined by R4 recover parent; quantifier 'most' kept"},
  "replaced_by": null,
  "gap": "for generated units: the gap this addresses",
  "decision": "for generated units: retained | revised | rejected | unresolved"
}
```

Rules enforced by the validator:

- `parent` must exist. A unit with children must have `status: decomposed`
  (or `replaced`) and a `reconstruction_check`.
- `status: primitive` must pass the configured convergence rule on its
  `history` (rounds after `history_reset_at`) and have no `open_splits`.
  Its current `reducibility.RR` must equal the RR of its **latest** history
  round (the vector reports where the challenges ended).
- Status must match the history class: an oscillating history requires
  `status: unstable`, and `unstable` requires an oscillating history.
  `resource_stopped` cannot sit on a converged or oscillating history (use
  `primitive` / `unstable` and record the budget on the verdict).
- `status: replaced` requires `replaced_by` pointing at an existing unit.
- **AB ≥ 3 requires a non-empty `assumptions` list.** Entries are IDs of
  premises/units (preferred: `trace` follows them) or short free text for an
  assumption not yet registered. A burden score with nothing listed is an
  error — name what is being assumed.
- `origin: generated` requires `gap` and `decision`.
- `decision: retained` also requires `supporting_evidence`: a non-empty list
  of existing evidence ids. Usefulness to the narrative is not support.
  `unresolved`, `revised` and `rejected` claim no established support.
- When a unit or scope materially changes, set `history_reset_at` to the
  number of history entries made obsolete, so only fresh rounds count.
  An oscillating prefix still blocks `primitive` until the reset moves past it.

## 5. Evidence

```json
{"id": "E1", "kind": "observation | reported_experience | empirical | deduction | interpretation | theological_premise | analogy | speculation | definition | normative",
 "provenance": "supplied | retrieved | recalled | inferred | generated",
 "citation": "full reference or URL; for Scripture the full verse text and version",
 "source_group": "G-src-1",
 "summary": "what it shows"}
```

`source_group` is required. Items sharing a group count as one line of
support (`coherence_check.py support` reports raw vs independent counts).
`provenance: retrieved` should carry a `citation`; the validator warns if not.
An item with `restatement_of: "E2"` must share E2's `source_group` (a
restatement is never an independent line).

## 6. Relations and edge semantics

```json
{"id": "R3", "type": "supports", "from": ["U1.1"], "to": "U1",
 "joint": false, "validity": "valid | invalid | questionable | ?",
 "coherence": {"C": {...}, "A": {...}, "U": {...}},
 "weight": {"criticality": 5, "alternative_support": [], "removal_effect": "..."},
 "note": "why this link holds or fails"}
```

Types: `depends_on`, `supports`, `contradicts`, `qualifies`, `defines`,
`evidence_for`, `alternative_to`, `distinguishes`, `infers`,
`jointly_inconsistent`.

- **Every relation needs `validity`** (`valid | invalid | questionable | ?`),
  including `evidence_for`, `alternative_to` and `distinguishes`. Use `"?"`
  when unassessed — omitting it is an error.
- `infers` = a joint inference: `from` is the full premise **set**, `joint:
  true`, at least two premises. Score the inference itself (validity + C).
  A separate `supports`/`infers` marked `valid` from a **proper subset** of
  that premise set to the same target is an error: it would let one premise
  appear to establish what needs the combination.
- `jointly_inconsistent`: `from` lists ≥ 3 members that cannot all hold
  together; `to` names the unit or region where the clash lands (often the
  target). Its `validity` is always `"invalid"` — validity here describes the
  member set (it cannot be held jointly), not the correctness of your finding.
  Pairwise clashes use `contradicts`.
- `alternative_to` and `distinguishes` should name the rivals; for
  `distinguishes`, `from` is the test/observation and `to` one hypothesis,
  with `"between": ["H1", "H2"]`.

**Propagation direction** (used by `trace` and `cycles`): a change in a
`from` member can affect `to` for every type **except** `depends_on`, where
`from` depends on `to`, so a change in `to` affects `from`.
`alternative_to` propagates both ways. Parent ↔ child links propagate both
ways (a child change reopens the parent's reconstruction; a parent change
reopens its decomposition). Every relation touching a changed node is itself
reported as affected.

## 7. Regions, global, verdict

```json
"regions": [{"id": "G1", "name": "causal chain", "members": ["U1.1", "R3", "U1"],
             "coherence": {...}, "aggregation_rule": "C,A = min over critical path; U = max"}],
"global": {"coherence": {...},
           "coverage_gaps": ["unexamined domain or source class"],
           "external_conflicts": ["E7 contradicts U2 at population scale"]},
"verdict": {"status": "supported | qualified | contradicted | unresolved | conditionally_supported | multiple_surviving",
            "conditional_on": ["F1", "F2"],
            "stop_reason": "converged | resource_limit | scope_limit | inconsistent_fixed_premises",
            "summary": "one or two sentences"}
```

`global.coverage_gaps` is required (an empty list must be a deliberate claim
that no material gap is known). `verdict.summary` is required.

Verdict rules enforced by the validator:

- `supported` / `conditionally_supported` are **clean** verdicts. They are
  rejected if the record has any coverage gap or external conflict, any
  `invalid` relation, any `jointly_inconsistent` relation, any critical weak
  link (criticality ≥ 4, no alternative support, and A ≤ 2, C ≤ 2, U ≥ 4 or
  invalid), or any failed `reconstruction_check`. Use `qualified`,
  `contradicted`, `unresolved` or `multiple_surviving` instead.
- `conditionally_supported` requires fixed premises; with fixed premises,
  bare `supported` is an error. A conditional investigation that has gaps
  uses e.g. `qualified` **with** `conditional_on` listing the fixed premises —
  that is how "conditionally supported, with qualifications" is recorded.
- `stop_reason: converged` is rejected while the target unit is `open` or any
  unit is `resource_stopped`.
- `stop_reason: inconsistent_fixed_premises` needs ≥ 2 fixed premises and
  verdict status `unresolved`.

## 8. Deferred register and assessment log

```json
"deferred": [{"id": "X1", "what": "branch or dependency", "why": "out of scope | resource | low priority",
              "could_change": "what it might change if pursued"}],
"assessment_log": [{"round": 2, "summary": "split U3; generated H1",
   "changes": [{"id": "U3", "field": "coherence.local.A", "from": 3, "to": 2,
                "reason": "E4 shares source with E2", "cause": "evidence | structure | rescope | criteria"}]}]
```

`cause` keeps genuine improvement (new evidence, better structure) apart from
movement caused by rescoping or changed criteria.

## 9. Minimal example

```json
{
  "schema_version": "1.0",
  "inquiry": {"question": "Does remote work raise productivity?", "target": "U1",
              "scope": "knowledge workers, post-2020 studies", "out_of_scope": ["manufacturing"]},
  "config": {"low_band_max": 1, "stability_tolerance": 1, "required_rounds": 3, "require_distinct_lenses": true},
  "premises": [],
  "units": [
    {"id": "U1", "parent": null, "original": "Remote work makes people more productive.",
     "analytical": "For knowledge workers, working remotely causes higher output per hour than office work.",
     "type": "claim", "origin": "supplied", "status": "decomposed",
     "assumptions": ["remote location, rather than who chooses it, is the operative difference"],
     "reducibility": {"RR": 4, "CP": 3, "SA": 3, "AB": 3, "UD": 3},
     "reconstruction_check": {"ok": true, "note": "U1.1 (measured difference) + U1.2 (causal attribution) via I1"}},
    {"id": "U1.1", "parent": "U1", "original": "more productive",
     "analytical": "Measured output per hour is higher for remote than office knowledge workers in the studied samples.",
     "type": "observation", "origin": "supplied", "status": "primitive",
     "reducibility": {"RR": {"score": 1, "why": "only further split is by study", "conf": "med"},
                      "CP": 1, "SA": 2, "AB": 2, "UD": 1},
     "history": [{"round": 1, "lens": "hidden_compound", "RR": 1},
                 {"round": 2, "lens": "scope_quantifier", "RR": 1},
                 {"round": 3, "lens": "obs_interp_concl", "RR": 1}]},
    {"id": "U1.2", "parent": "U1", "original": "makes",
     "analytical": "The difference in U1.1 is caused by location rather than selection of who works remotely.",
     "type": "relationship", "origin": "inferred", "status": "open",
     "assumptions": ["the people who work remotely are not already the higher-output workers"],
     "reducibility": {"RR": 3, "CP": 2, "SA": 1, "AB": 4, "UD": 4}}
  ],
  "evidence": [],
  "relations": [
    {"id": "I1", "type": "infers", "from": ["U1.1", "U1.2"], "to": "U1", "joint": true, "validity": "questionable"}
  ],
  "regions": [],
  "global": {"coherence": {}, "coverage_gaps": ["no non-self-report output measures examined"]},
  "verdict": {"status": "unresolved", "conditional_on": [], "stop_reason": "resource_limit",
              "summary": "Causal attribution U1.2 unassessed."},
  "deferred": [],
  "assessment_log": []
}
```
