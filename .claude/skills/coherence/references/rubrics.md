# Coherence — scoring rubrics

All scores are **anchored judgement ratings on 0–5**, not probabilities. Every
score carries a one-line justification and a confidence (`high` / `med` /
`low`). Use `?` when the assessment cannot be made yet and `n/a` when the
dimension does not apply. Never substitute a number for `?` to make a table
look complete.

Contents: 1. Reducibility vector · 2. Stopping configuration · 3. Challenge
lenses · 4. Coherence vector (C/P/A/R/D/U) · 5. Scales · 6. Evidence kinds ·
7. Structural weight · 8. Aggregation rules

---

## 1. Reducibility vector (higher = more residual difficulty)

### RR — Residual reducibility
Likelihood that another *meaningful* decomposition remains.

| | Anchor |
|---|---|
| 0 | No meaningful split conceivable within scope; every attempted lens yields only rewording. |
| 1 | A split is imaginable but would only fragment wording or restate the same claim. |
| 2 | A minor split is possible; it would expose a small, low-consequence distinction. |
| 3 | A meaningful split is likely; at least one candidate subclaim could vary independently. |
| 4 | Clearly compound; two or more independently assessable parts already visible. |
| 5 | Heavily bundled (e.g. observation + interpretation + conclusion + causal claim in one sentence). |

### CP — Compoundness
How many independently assessable ideas remain bundled *now* (RR is about
whether further splitting is possible; CP is about what is still bundled).

| | Anchor |
|---|---|
| 0 | Single concept/distinction/relationship. |
| 1 | Single claim with an inseparable qualifier. |
| 2 | One main claim plus a separable but minor qualifier or condition. |
| 3 | Two independently assessable claims. |
| 4 | Three or more, or a claim plus a hidden inference. |
| 5 | Many claims of different kinds fused together. |

### SA — Semantic ambiguity
| | Anchor |
|---|---|
| 0 | Meaning, scope and quantifiers are fixed. |
| 1 | Minor vagueness that would not change any assessment. |
| 2 | One term or quantifier admits readings that differ slightly in consequence. |
| 3 | A term, quantifier, modal or causal word admits readings that would change an assessment. |
| 4 | Several such ambiguities, or the central term is undefined. |
| 5 | The unit cannot be assessed until meaning is fixed. |

### AB — Assumption burden
| | Anchor |
|---|---|
| 0 | No unestablished assumptions beyond definitions. |
| 1 | Relies only on widely corroborated background. |
| 2 | Relies on a plausible but unchecked assumption of low consequence. |
| 3 | Relies on an unchecked assumption that matters to the conclusion. |
| 4 | Relies on several such assumptions, or one contested one. |
| 5 | Stands or falls entirely on an unestablished or disputed assumption. |

### UD — Unresolved dependency burden
| | Anchor |
|---|---|
| 0 | All dependencies defined and assessed. |
| 1 | Minor dependencies deferred; their failure would not change the unit. |
| 2 | A dependency is assessed only provisionally. |
| 3 | A material dependency is undefined or unassessed. |
| 4 | Several material dependencies undefined, or one critical one. |
| 5 | The unit's meaning or support depends on something not yet investigable. |

---

## 2. Stopping configuration (defaults are operating choices)

```json
"config": {
  "low_band_max": 1,
  "stability_tolerance": 1,
  "required_rounds": 3,
  "require_distinct_lenses": true
}
```

A unit converges when its **last `required_rounds` challenge rounds** all have
RR ≤ `low_band_max`, the spread of RR across those rounds is ≤
`stability_tolerance`, each round used a different lens, none of the RR values
is `?`, and no `open_splits` remain. Classification of other histories:

| History pattern | Classification |
|---|---|
| Last N rounds low, stable, distinct lenses | `converged` → may be marked `primitive` |
| Last N rounds stable but ≥ low band | `stable_high` → keep decomposing or `unresolved` |
| At least one reversal whose swings exceed tolerance | `oscillating` → `unstable` |
| Any of last N is `?` | `unknown` → cannot stop on that basis |
| Fewer than N rounds | `insufficient_rounds` |
| Repeated lens within last N | `lens_repeat` → not convergence evidence |
| Low but spread > tolerance | `not_stable` |

Resource exhaustion is a *status* (`resource_stopped`) chosen by the analyst;
it is never inferred from score history. Appending low RR scores after a
reversal does not converge: the reversal still counts until `history_reset_at`
moves past it (a new series after a real change of meaning or scope).

`required_rounds` must be at least 2. Distinct lenses are mandatory;
`require_distinct_lenses: false` is not a valid setting. Repeating one lens
is not a challenge round.

---

## 3. Challenge lenses

Use a different one per round. Record the lens name in the history.

1. `hidden_compound` — Is more than one claim hiding in the wording?
2. `independent_variation` — Could part X be true while part Y is false?
3. `implicit_relation` — Does "so", "because", "therefore", "leads to" hide an intermediate step?
4. `missing_assumption` — What must also be true for this to hold?
5. `scope_quantifier` — Do "all / most / some / always / can / must" or scope boundaries change the claim?
6. `obs_interp_concl` — Is an observation fused with its interpretation or conclusion?
7. `definition` — Does a key term need fixing before the unit can be assessed?
8. `counterexample` — Does a concrete counterexample bite only part of the unit (a sign it is compound)?

Add domain-specific lenses if useful; they must still be substantively new.

---

## 4. Coherence vector

C, P, A, R, D: **higher = stronger**. U: **higher = more unresolved burden**.

### C — Coherence (consistency + justified integration)
| | Anchor |
|---|---|
| 0 | Self-contradictory or contradicted by other accepted units in scope. |
| 1 | Serious tension with other units; integration relies on an invalid step. |
| 2 | Consistent but poorly integrated; links are asserted rather than justified. |
| 3 | Consistent and integrated through mostly justified links; some loose joints. |
| 4 | Consistent; links justified; minor unexplained tension. |
| 5 | Fully consistent, integrated by justified links; no known tension in scope. |

### P — Precision
| | Anchor |
|---|---|
| 0 | Meaning cannot be stated. |
| 1 | Key term or scope undefined; several readings live. |
| 2 | Main meaning clear; quantifier/scope/modality ambiguous in a way that matters. |
| 3 | Clear meaning; minor ambiguity of limited consequence. |
| 4 | Clear meaning, scope and qualifiers. |
| 5 | Operationally precise; it is clear what would satisfy or violate it. |

### A — Anchoring (judged by claim kind — see §6)
| | Anchor |
|---|---|
| 0 | Anchored only by assertion, or by a source shown to be unreliable. |
| 1 | Weak: anecdote, analogy or a single correlated source. |
| 2 | Some appropriate support, with significant gaps or a single line of evidence. |
| 3 | Appropriate support from at least one solid line; moderate gaps. |
| 4 | Multiple independent appropriate lines, or a sound deduction from well-anchored premises. |
| 5 | Strong, independent, appropriate support; or a valid deduction from fixed/definitional premises. |

For a **fixed premise**, A is `n/a` inside the conditional investigation (it is
given). For a **definition**, A judges whether the definition is used
consistently and fits the inquiry, not whether it is empirically "true".

### R — Reach (earned explanatory coverage)
| | Anchor |
|---|---|
| 0 | Explains nothing beyond restating itself. |
| 1 | Covers its immediate case only. |
| 2 | Covers some related observations; extensions untested. |
| 3 | Covers the main observations in scope. |
| 4 | Covers main observations plus some not used in its construction. |
| 5 | Covers broad, independent observations, including novel ones, without ad hoc additions. |
Claimed reach beyond what is earned is scored at the earned level, with the
overreach noted.

### D — Discrimination
| | Anchor |
|---|---|
| 0 | Compatible with every outcome; nothing could count against it. |
| 1 | Only vague conditions would count against it. |
| 2 | Some conditions would count against it, but rivals predict the same. |
| 3 | Makes at least one prediction or entailment that differs from a rival. |
| 4 | Several distinguishing predictions; a clear test exists. |
| 5 | Sharply distinguishes rivals; a decisive test is specified and feasible. |

### U — Unresolved dependencies (higher = worse)
| | Anchor |
|---|---|
| 0 | No outstanding assumptions or missing bridges. |
| 1 | Minor deferred items that cannot change the assessment. |
| 2 | Some provisional dependencies. |
| 3 | A material assumption or bridge is unresolved. |
| 4 | Several material, or one critical, unresolved. |
| 5 | The assessment rests on something not yet assessable. |

---

## 5. Scales

- **Local** — the unit and its immediate inferences.
- **Regional** — a connected cluster (name it, list its member IDs).
- **Global** — the full investigated structure plus relevant external
  knowledge *actually examined*. Every global row lists `coverage_gaps`.

A region or the whole can score **lower** than all its members (an invalid
link, a joint inconsistency) — or higher (mutual constraint between
independently anchored parts). Explain either.

---

## 6. Evidence kinds

Tag each evidence item and judge A by what is appropriate to its kind.

| Kind | Appropriate support | Typical pitfall |
|---|---|---|
| `observation` | direct, reproducible, documented | mixed with interpretation |
| `reported_experience` | testimony; weigh number, independence, conditions | treated as population data |
| `empirical` | studies, data, replication | single study treated as settled |
| `deduction` | validity + premise status | sound-looking but invalid |
| `interpretation` | fit to data vs rival readings | presented as observation |
| `theological_premise` | textual basis (verse quoted in full), interpretive tradition | interpretation presented as plain text |
| `analogy` | relevant similarity, disanalogies checked | treated as proof |
| `speculation` | coherence, testability | treated as finding |
| `definition` | consistency, fit to usage | used equivocally |
| `normative` | argument from accepted values/principles | penalised for lacking empirical data |

Provenance: `supplied` (by the user/material), `retrieved` (fetched this
session — cite), `recalled` (from model knowledge — mark as such, verify if
material), `inferred`, `generated`.

---

## 7. Structural weight (separate from strength)

For each unit or relation bearing on a conclusion record:

- `criticality` 0–5 — how much the conclusion depends on it
  (5 = conclusion fails if it fails).
- `alternative_support` — IDs of other independent routes, or `none`.
- `removal_effect` — one line: what happens to the conclusion if removed,
  weakened, reversed.

**Critical weak link** = criticality ≥ 4 and (A ≤ 2 or C ≤ 2 or U ≥ 4, or the
relation is invalid) with no alternative support. Always surface these in the
output, regardless of aggregate appearance.

**Correlated support.** Give each evidence item a `source_group`. Items in the
same group count as **one** line of support for A. A restatement of a unit is
not evidence for it.

---

## 8. Aggregation rules

Aggregates are navigation aids, not verdicts. If you show one:

- Use the **minimum** over critical-path members for C and A (a chain is as
  strong as its weakest essential link), and the **maximum** for U.
- Never average across a contradiction or an invalid inference — report the
  failure instead.
- Never multiply scores.
- Always show the underlying vectors and any critical weak links beside it.
- State the rule used, e.g. "Regional C = min over critical path {U1, I2, U4}".
