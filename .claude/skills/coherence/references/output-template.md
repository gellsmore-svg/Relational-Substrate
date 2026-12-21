# Coherence — output templates

Scale the presentation to the task. The **compact** form suits a short claim
or a conversational request; the **full** form suits research questions,
long arguments, or an explicit request for rigour. Compression may shorten
prose, never drop a material uncertainty, assumption, critical weak link
or coverage gap.

---

## Full template

```markdown
# Coherence: <short name of the inquiry>

## 1. Answer and status
**Status:** <supported | qualified | contradicted | unresolved | conditionally supported | several hypotheses survive>
<2–4 sentences: what holds, what doesn't, and the single most important reason.>
**Stop reason:** <converged within scope | resource limit reached at … | scope limit | inconsistent fixed premises>

## 2. Scope and conditions
- **Inquiry:** …
- **In scope / out of scope:** …
- **Definitions used:** …
- **Fixed premises:** none (default) | F1 "<exact user wording>", F2 "…" — *all conclusions below are conditional on these.*
- **Background relied on provisionally:** …
- **Settings:** low band RR ≤ 1, tolerance ±1, 3 distinct-lens rounds (defaults) | <changed values and why>

## 3. Logical account
<The argument in communication order: start from the most accessible
consequence, bring in prerequisites as needed, mark each step with unit IDs
(U…, R…, I…) so the reader can trace it. Mark where the chain is strong,
where it is merely coherent, and where it breaks.>

## 4. CUV assessment
| ID | Analytical wording | Type / origin | RR CP SA AB UD | C P A R D U | Status | Crit. |
|---|---|---|---|---|---|---|
| U1.1 | … | observation / supplied | 1 1 2 2 1 | 4 4 3 2 3 1 | primitive | 3 |

<One line per material score justification, especially for low A/C, high U,
and every critical weak link.>

## 5. Critical relationships
| ID | Type | From → To | Joint? | Validity | C A U | Note |
|---|---|---|---|---|---|---|

<Compact diagram when the graph shape matters, e.g.:>
    U1.1 ─┐
          ├─(I1 joint, valid)→ U1      U1.2: AB 4, UD 4 ← critical weak link
    U1.2 ─┘
<Cycles found and whether they are vicious or mutual constraint.>
<Joint inconsistencies (≥3 members).>

**Regional / global**
| Scale | Members | C P A R D U | Aggregation rule | Note |
|---|---|---|---|---|
| Regional G1 | … | … | min over critical path | … |
| Global | all | … | … | coverage gaps: … |

## 6. Alternatives
| Hypothesis | Origin | Support (independent lines) | Key weakness | Status |
|---|---|---|---|---|
**Distinguishing tests:** <observation or argument that would separate the survivors.>
**Generated proposals:** <each: gap addressed → assumptions → result: retained / revised / rejected / unresolved>

## 7. Unresolved matters
- **Assumptions carried:** …
- **Deferred register:** X1 … (could change: …)
- **Coverage gaps / unexamined domains:** …
- **Resource limits:** …

## 8. Next investigation
<1–3 items most likely to change the result, highest downstream impact first.>

<Record: path/to/record.json — validated with coherence_check.py (structure only; not a truth check).>
```

---

## Compact template

```markdown
**Status:** <…> — <one-sentence answer>. *(Conditional on F1, F2 if any.)*

**Units**
| ID | Unit | RR | C P A R D U | Status |
|---|---|---|---|---|

**Critical link:** <the relation or premise the verdict most depends on, and its condition.>
**Best alternative:** <rival + what would distinguish them.>
**Unresolved:** <assumptions, gaps, limits — one line each.>
**Next:** <the one check most likely to change the answer.>
```

---

## Writing notes

- Put the answer first; put the working after it.
- Use unit IDs in the prose account so every claim is traceable.
- Show `?` and `n/a` as they are; don't fill gaps with numbers.
- Generated material is always labelled *generated* where it first appears.
- When Scripture is used as evidence, quote each relied-upon verse in full
  (KJV by default) where it is discussed, then give the interpretive step
  separately ("Textually: … / Inference: …").
- Distinguish **retrieved** (cite), **recalled** (mark), **inferred**.
