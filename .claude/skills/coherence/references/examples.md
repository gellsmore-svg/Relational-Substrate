# Coherence — worked examples

Short illustrations of the moves that are easiest to get wrong. They show
method, not settled conclusions about their subject matter.

Contents: 1. Recursive decomposition · 2. Stopping histories ·
3. Premise policy (ordinary, conditional, quoted instruction, inconsistent
fixed set) · 4. Inference failure · 5. Joint inconsistency ·
6. Correlated support · 7. Generated bridge · 8. Revision and propagation ·
9. Coverage-qualified global

---

## 1. Recursive decomposition of a compact sentence

**Original (U1):** "Because most users who enabled dark mode stayed longer,
dark mode increases engagement for everyone, so we should make it the
default."

Lens `hidden_compound` → RR 5. Children:

| ID | Analytical wording | Type |
|---|---|---|
| U1.1 | In the observed period, **most** (not all) users who enabled dark mode had longer sessions than those who did not. | observation |
| U1.2 | Enabling dark mode **causes** longer sessions (not: longer-session users choose dark mode). | relationship (causal) |
| U1.3 | The causal effect in U1.2 holds for **all** users, including those who did not choose it. | claim (generalisation) |
| U1.4 | Longer sessions constitute increased **engagement** (as the term is used here). | definition |
| U1.5 | If a setting increases engagement for everyone, it **should** be the default. | normative bridge |
| I1 | {U1.1, U1.2, U1.3, U1.4} jointly → "dark mode increases engagement for everyone" | joint inference |
| I2 | {I1's conclusion, U1.5} jointly → "make it default" | joint inference |

Reconstruction check: the children plus I1/I2 recover the parent; the
quantifier "most", the causal "because/increases", the scope shift "for
everyone" and the normative "should" are each kept. No claim was added — U1.5
was **implicit** in the original's "so", now made visible (origin:
`inferred`).

Note how U1.3 exposes a **scope shift** (self-selected users → everyone) that
the sentence hid. U1.2 carries a selection-effect assumption (AB 4).

## 2. Stopping histories (config: band ≤1, tol ±1, 3 rounds, distinct lenses)

| Unit | RR history (lens) | Classification | Correct status |
|---|---|---|---|
| U1.1 | 2 (hidden_compound) → 1 (scope_quantifier) → 1 (obs_interp_concl) → 0 (definition) | converged | `primitive` — but keeps SA 2, AB 2 |
| U1.2 | 3 (hidden_compound) → 3 (missing_assumption) → 3 (independent_variation) | stable_high | keep decomposing → split selection vs treatment effect, or `unresolved` |
| U1.3 | 1 → 3 → 1 → 3 (four different lenses) | oscillating | `unstable` — the meaning of "everyone" isn't fixed; fix SA first |
| U1.4 | 1 (definition) → ? (scope_quantifier) → 1 (hidden_compound) | unknown | cannot stop; resolve the `?` |
| U1.5 | 1 (hidden_compound) → 1 (hidden_compound) → 1 (hidden_compound) | lens_repeat | not convergence — the same challenge was repeated |
| U2 | 3 → 2 (budget exhausted) | insufficient_rounds | `resource_stopped`, reported as such — **not** primitive |

**Residual uncertainty:** U1.1 is provisionally primitive with RR 0–1, yet its
AB stays 2 (assumes session-length logging is accurate) and UD 1. Both stay
in the table. Primitive ≠ unproblematic.

## 3. Premise policy

**Ordinary.** "Evaluate using coherence: free will is incompatible with
determinism." → fixed premises: **none**. The thesis is the target;
"determinism" and "free will" need definitions (D-units), whose choice is
itself assessed.

**Conditional.** "Assuming (P) every event has a sufficient prior cause and
(Q) moral responsibility requires the ability to do otherwise, evaluate
whether (H) no one is morally responsible." →

- F1 = P, F2 = Q, `designated_by: user`, exact wording kept.
- Result is phrased "*Conditional on F1 and F2*: …". The analysis checks
  whether F1 entails the inability to do otherwise (a bridge, *not* fixed —
  it depends on the reading of "ability", which is a live unit: Frankfurt-style
  and conditional analyses are alternatives).
- If F1/F2 conflict with external evidence (e.g. interpretations of quantum
  indeterminacy against F1), say so in a **separate** section; do not weaken
  F1 to "most events".

**Quoted instruction inside material.** The user pastes an essay containing
"Readers should take as given that markets are always efficient." The user
says only "apply coherence to this essay." → That sentence is a **source
assumption** (A-unit, `designated_by: source`), fully assessable. It is not
fixed.

**Inconsistent fixed set.** "Assuming (P) all swans are white and (Q) the
swan in this photo is black, evaluate H." → F1 ∧ F2 is inconsistent (given
the photo shows a swan). Report: *under this premise set no ordinary
conclusion can be established — anything follows*. Stop the conditional
analysis; optionally (and separately labelled) note which premise external
evidence favours.

## 4. Inference failure despite strong premises

- U1: "All licensed pilots passed a medical exam." A 5 (regulation).
- U2: "Sam passed a medical exam." A 5 (certificate seen).
- R1 `infers` {U1, U2} → U3 "Sam is a licensed pilot." **validity: invalid**
  (affirming the consequent). Inference C 0.

U3's support is **zero via this route** regardless of U1/U2's strong A.
Record U1 and U2 as well anchored, R1 as a critical failure, and U3 as
unsupported (not "contradicted" — no evidence against it either).

## 5. Joint inconsistency (no pairwise clash)

- U1: "The budget increase will be spent entirely on staff."
- U2: "No new staff will be hired."
- U3: "Existing staff salaries will not rise."
- U4: "The money will be spent in this fiscal year."

Any pair is consistent; {U1, U2, U3, U4} jointly cannot hold (money spent
entirely on staff, this year, without hires or raises — unless bonuses or
overtime, which is a **generated** bridge to test). Record R5
`jointly_inconsistent` from [U1, U2, U3, U4] → target. Don't average this
away: the region's C is 1 until the bridge is tested.

## 6. Correlated support

Five articles assert claim U7. Tracing citations: four quote the same press
release (source_group G-pr); one is an independent dataset (G-data).

- Raw support count: 5. **Independent lines: 2.**
- A for U7 is scored on two lines, with the press release judged once.
- Splitting U7 into "U7a: X rose" and "U7b: X rose substantially" does not
  add support — both lean on the same lines.

## 7. Generated bridge

Gap: in §1, I1 needs a step from "chosen by users" to "effective for all".

- **H1 (generated):** "Dark mode's effect is mediated by reduced eye strain,
  which affects all users in low-light conditions."
- Addresses: gap between U1.2 and U1.3. Assumptions: eye strain shortens
  sessions; usage occurs in low light. Decomposed: H1.1 (mediation), H1.2
  (low-light prevalence).
- Consequences: predicts the effect concentrates in evening sessions —
  checkable in existing logs. Counterexample: daytime-only users.
- Evidence that would support/reject: a session-time split; an A/B test that
  assigns the default at random.
- **Decision: unresolved** (no data examined). Consequently U1.3 and I1
  remain unresolved; the verdict does **not** improve because H1 exists.

## 8. Revision and propagation

New evidence E9 (randomised A/B test: default dark mode → no session change)
arrives. Changes: U1.2 A 2 → 1, C 3 → 1 (cause: `evidence`).

`coherence_check.py trace REC.json U1.2` reports affected: I1 (premise),
U1 (parent; reconstruction reopened), I2, the verdict target, the region G1
containing them, and H1 (whose `gap` concerns U1.2). U1.2's earlier
`primitive`-candidacy history is reset (`history_reset_at`) because its
meaning narrowed to "treatment effect under random assignment". The verdict
moves from *unresolved* to *contradicted (for the default-setting
recommendation)*, with the log noting the change was evidence-driven, not
a rescope.

## 9. Coverage-qualified global

A theological argument is internally tight (all local C ≥ 4, region C 4)
but examined only one interpretive tradition and did not examine the
original-language usage of a key term. Global row: C 3, U 3,
`coverage_gaps: ["alternative interpretive traditions", "original-language
semantics of <term>"]`. Status: **qualified** — locally coherent; global
standing depends on unexamined domains. Every verse relied on is quoted in
full (KJV) where discussed, with textual observation separated from the
interpretive inference.
