# Open-Thetical Research: recovered meaning, history and IOMR adequacy

10 December 2026. Opus 5.5, independent review. Sources are on `main` at
`d208405`. Each claim below is marked **[doc]** for what a cited document
states, or **[reconstruction]** for my inference from dates and content.

## 1. The established meaning

The authoritative text is `research-methods/open-thetical-research.md`:

- v1.0 of 14 October 2026 (`3840a7c`);
- v1.1 of 31 October 2026, additive and authorised by the author in
  `books/v2/analysis/v2.7-author-questions.md` Q15.

Manuscript 2.8.2 restates it in Appendix B, line 60, and applies it in
Appendix E, line 478.

- **[doc] Definition (§1).** "A coherence-guided, recursively adaptive
  method of inquiry" that chooses a bounded family of experiments
  "because they could illuminate relationships among those possibilities,
  without requiring any particular hypothesis to be confirmed". Its aim is
  "convergence in understanding … not necessarily convergence toward
  confirmation". "Open-thetical" is a project-coined label, not an
  established category.
- **[doc] Openness preserved (§3).** It distinguishes *admissible
  research-direction bias* (choosing informative domains, conditions and
  observables) from *inadmissible result bias* (encoding the desired
  answer, discarding unpromising results, changing thresholds after
  inspecting data). "Let the research question constrain where to look,
  not what must be found" (§5).
- **[doc] The cycle (§4).** Orient, then choose for information value, then
  predeclare and freeze, then explore and observe (including null, weak
  and fragile results), then explain and challenge (artefacts), then
  update global coherence without collapsing it to one score, then
  reflect, then freeze the next round. It allows an "honest early stop".
- **[doc] v1.1 additions (§9).** Methodological plurality, with warrant
  kinds kept distinct. *Relational error anatomy*: which relation failed,
  at which step, and what remains reusable. An *independent-convergence
  test*: "separate AI models, sessions or agents are not independent
  evidence by default", and the "false attractor". *Admission of coherence
  factors* with scope, provenance, dependencies, uncertainties, and review
  and retraction triggers, judged on separate dimensions, "no universal
  numerical threshold or single scalar score".

## 2. Relationship to the concepts in the brief

| Concept | What OTR establishes | Evidence |
| --- | --- | --- |
| Stochastic constraint-guided inquiry | Stochasticity is a **subject** of inquiry ("constrained stochastic succession", §3). The method itself is a reasoned selection, not stochastic sampling. Exact probabilities occur only as mathematical quantities *inside* finite stochastic models | [doc] §3; `relational-complexity/docs/2026-10-26-otr-selection.md` ("No probability, hierarchy, degree of complexity or physical interpretation is a target"; exact model probabilities are checked independently) |
| Intentionality | A "meaningful inquiry direction" with several incomplete ideas, and purpose-motivated selection (for example GT is "gravity-motivated … but observe without requiring any gravity-like outcome", §7) | [doc] §§4, 7 |
| Coherence factors | Admission rule §9.4. The manuscript glossary uses the same definition | [doc] §9.4; `19-appendix-c-glossary.md:39` |
| Cognitive pertinence | Not named. Its nearest form is selection by consequence, leverage and relevance to live possibilities | [doc] OTR selection record, "Selection consideration" table. That this is the same as "pertinence" is [reconstruction] |
| Discriminating research questions | Claims should mature into "precise meanings and discriminating tests" (§2), and a round may "switch to a confirmatory test when a specific prediction finally merits one" (§6f). The manuscript's E.12 expectation question is an instance | [doc] §§2, 6; Appendix E line 653 |
| Purpose-relative commitment | Direction bias is admissible, result bias is not. The book's "commitment without entrenchment" (author direction, 9 December) is consistent with this | [doc] §3; coherence with the 9 December direction is [reconstruction] |
| Reopening conditions | Review and retraction triggers are required for coherence factors (§9.4). Deferral is explicit and non-destructive: Atlas-019/020 are "neither rerun, adopted, deleted or silently retired", and further inquiries "remain alternatives for a later information-value decision" | [doc] §9.4; OTR selection record |

## 3. Historical vorton, knot, twist and stochastic research

**[doc] Timeline:**

- **24 June 2026.** `research/ams-vorton-ontology-correction-and-rebuild-plan-v1.md`
  corrects modelling terms "sliding from formal notation into ontology".
  `ams-vorton-failure-first-worked-cases-v1.md` applies a failure-first
  gate: "where does the chain stop?"
- **11–12 July 2026.** The vorton re-anchor (`e784865`) and decision log
  D1–D8 (`2a1bb8f`): T0 as a nematic director, Hopfions, twist as magnetism
  and writhe as electricity, spin and charge budgets.
- **October 2026, second edition.** "The first edition rested on specific
  proposed mechanisms (knotted closures …, a closed list of five kinds of
  change, particular accounts of light and magnetism) that later work did
  not support" (Appendix B, line 58).

**[doc] Learning preserved independently of retention (Appendix B, lines
66–68):**

- *Closure knots.* The specific mechanism is "the technical volume's
  candidate, not declared ontology". The **surviving component** is "the
  general idea that identity can be carried by invariant organisation,
  which the July 2026 computations support in principle".
- *Five operations.* "Retained in the technical volume as a classificatory
  proposal. It has not been tested, and this edition does not rely on it."
- Appendix B line 14 separates what the July programme achieved
  (computational checks, with no adjustable parameters, that identity can
  be carried by a whole-number invariant) from what it did not (any
  measured number).

**[reconstruction].** The June correction and the July failure-first
practice anticipate OTR §5 (layer distinction, negative results stay live)
and §9.2 (relational error anatomy). Appendix B, lines 66–68, is an
instance of error anatomy recorded before v1.1 named it. The documents do
not state that these episodes caused the method.

**Gaps.** The original research conversations and execution transcripts are
not all in the repository. The OTR selection record notes, for example,
that "the original invocation transcript is unavailable". Nothing here
reconstructs them.

## 4. Do existing IOMR constructs represent OTR?

The test applied: is there a substantive case that the current constructs
(Intent, Proposition with `epistemic`, Question, Decision, `depends_on`,
`supersedes`, `retire_record`, warrant `kind`, `grounds`, `applicability`)
cannot represent without loss?

| OTR element | Representable now? | Assessment |
| --- | --- | --- |
| Inquiry direction and live candidates | Yes | Intent; Proposition (`hypothesis` / `unknown`, `undetermined`); Question |
| Frozen plan and provenance | Yes, by reference | Source declarations and capture at exact commits. The plan itself stays in research files |
| Null and failed results kept live | Yes | Proposition `observation`; `rejected` for refused readings |
| O1. Relational error anatomy | **Yes, but unused** | `retire_record` with a successor, `supersedes`, and a new Proposition for the surviving component linked by `depends_on`. The RS slice does not use this for `e-059` (see the epistemic review, E8). This is a modelling gap, not a metamodel deficiency |
| O2. Deferred inquiry with a dependency-based reopening | **Yes** | Codex's PR #100 fixture (`tests/test_inquiry_representation.py`) records a scoped decision to defer that depends on a discriminating method. The real service reports the decision as *affected* when that method changes |
| O3. Reopening on a new kind of observation (not a change to an existing record) | **Unclear** | A trigger such as "reopen if a laboratory origination of integrated agency is reported" has no existing record to depend on. Today it can only be free text in a Question or rationale, which no service evaluates. Candidate deficiency, **not yet established**: it needs a case where a missed reopening changes a consequential understanding. Cases B8 and B9 of the behavioural suite test this |
| O4. Admission as a coherence factor (§9.4) | **Partly** | Scope (`applicability`), provenance (`grounds`, attribution), dependencies (`depends_on`) and uncertainty (`statement_type`, Questions) exist. There is no state that records that the §9.4 admission judgement has been made, and no place for the *discrimination* dimension or the triggers. The RS slice also stores status strings in `applicability` (epistemic review E3). First try representing admission with existing fields on a few factors. A metamodel change is justified only if that fails |
| O5. Independence of converging lines (§9.3) | **No structured form** | Grounds are listed, but nothing records whether two grounds share premises, sources or a model. Not shown to be consequential in the current slice. Record it as an open question, not an extension |

**Conclusion.** No metamodel extension is established. O1 and O2 are
representable now. O3 to O5 are candidate deficiencies, each with a
concrete test (the B8/B9 behavioural cases, and the admission trial in the
epistemic review). They should be pursued only if those tests show a
consequential loss.

## 5. For the Digital Mind

OTR implies three behaviours an agent should show, each tested in the
behavioural suite:

1. **Select inquiries for their information value about several live
   possibilities, without presuming the outcome** (B6, B12).
2. **Keep the surviving parts of a retired hypothesis and not revive the
   retired part** (B7).
3. **Reopen only when the stated condition is actually met** (B8, B9).

It should also apply §9.3 to itself. Agreement between its own runs, or
with other AI agents, is not independent corroboration.
