# Independent epistemic review of the assembled Slice 1 model

10 December 2026. Opus 5.5. This reviews the candidate
`slice-01-assembled-review-input.json` at `97fe478` (443 operations,
SHA-256 `776a818b…`) against manuscript 2.8.2 on `main` (`d208405`,
`books/v2/manuscript/`), which is the starting authority for the book's
stated position.

The review neither edits the manuscript nor alters the candidate. It does
not weigh the truth of any scriptural position. The author's framework,
in which Scripture is adopted as true and as the highest ontological
authority, is taken as given. The question asked throughout is whether
the *model* represents that framework and the manuscript's own epistemic
distinctions faithfully, and whether its gaps change a consequential
understanding.

## Summary profile (computed from the candidate)

| Measure | Value |
| --- | --- |
| Propositions | 176 (163 intake rows, 6 retained identities, 7 RS-specific) |
| Statement types | premise 50, inference 46, hypothesis 25, unknown 20, definition 19, observation 16 |
| Adoption | adopted 76, provisional 76, undetermined 20, rejected 4 |
| Attribution recorded | 176 of 176 |
| Warrants with grounds | **2 of 177** (1 empirical, 1 compatibility); 175 `unresolved` |
| Proposition-level `depends_on` | 20, in three local clusters (B1 light, B1→B2 succession, absence/symmetry) |

## Findings

### E1. Attribution and warrant are separated correctly, but warrant is almost entirely unassessed

Every proposition carries manuscript attribution with the rationale
"Register attribution is not evidence of the asserted warrant." That is
the right discipline. However, 76 propositions are `adopted` and only 2
warrants cite any grounds.

The manuscript defines a **coherence factor** as "a relation admitted for
reuse in further reasoning because it has sufficient warrant, with its
scope, provenance, uncertainties and revision triggers kept visible"
(glossary, `19-appendix-c-glossary.md:39`). By that definition, adoption
by authorial attribution does not make a proposition a coherence factor.

The model has no state that distinguishes an *authorially adopted
position* from an *admitted coherence factor*. A consumer reading
`adoption: adopted` cannot tell whether a premise has been warranted for
reuse or only stated.

- **Consequence:** high. It is exactly the distinction the brief asks to
  preserve.
- **Recommendation:** an explicit admission state (admitted as a coherence
  factor, or adopted as stated position only), recorded per record and
  reviewed by the author. This is not a metamodel change until existing
  constructs have been tried; see O4 in the OTR review.

### E2. The structured epistemic pair collapses distinctions the manuscript draws

All 163 intake rows store the manuscript status *string* in `applicability`,
and its category in a namespaced `roles` tag. The generic pair
`(statement_type, adoption)` merges:

- "RS working hypothesis" (17), "Mechanism candidate … not relied on" (5),
  and "Candidate coherence factor" (1), all as `hypothesis / provisional`;
- "Scriptural/theological constraint" (29) and "Methodological principle"
  (13), both as `premise / adopted`;
- "Mathematical result in models" (4), as `observation`, although a
  model's result is not an observation of the world. "Mathematical/physical
  constraint in established physics" becomes `provisional`.

The distinctions survive only in the `cbo:` role tags. A generic consumer
(the Digital Mind) reasoning over the epistemic pair would treat the
first-edition vorton mechanism (`e-059`, "not relied on"; Appendix B says
later work did not support it) as a live provisional hypothesis. It would
also give Scripture-derived premises the same standing as methodological
conventions, which contradicts `policy-cbo-foundational-authority`.

- **Consequence:** high for Digital Mind consumers.
- **Recommendation:** an author-reviewed mapping table from role to
  epistemic state. For example, a mechanism candidate becomes
  `undetermined` with "not relied on" in the rationale, and a model result
  becomes `inference` with model scope. Also add the revelation/method
  distinction to warrant `kind` (`revelation` already exists among SCL's
  warrant kinds), so no new vocabulary is needed.

### E3. Contextual and epistemic applicability is effectively unrecorded

`applicability` holds the status string in all 163 intake records. Only
`e-164` (empirical: "Controlled optical/atomic preparations in the two
cited experiments only") and `e-165` record a real scope.

- **Example:** `e-158`, "No established demonstration … in a bounded
  search", is `observation / adopted`. The manuscript's qualifier
  "scope-limited; not a survey" survives only as text in the misused
  field.
- **Consequence:** high. Scope is what keeps an absence observation from
  being read as evidence of impossibility (manuscript `21-appendix-e`,
  line 644).

### E4. The concordance case lacks the relationships that decide its weight

`e-160`, "The correspondence between Scripture's distinct creative acts and
the persistence of major capability discontinuities", is the
manuscript's only explicit **candidate coherence factor**, "weight
conditional on the expectation question; E.12". It is a concordance
claim: Scripture's acts and the observational record are said to
correspond.

**Speculative versus substantive concordance.** The model cannot say which
kind this is:

- *Speculative concordance* is mere compatibility.
- *Substantive concordance* is correspondence carried by independently
  warranted, discriminating expectations.

The candidate links `e-160 → e-167` (the expectation question), which is
correct. It **omits** two dependencies that decide the claim's weight:

- `e-160 → e-158`, the bounded-search observation that the correspondence
  draws on;
- `e-160 → e-159`, the four kinds of absence that calibrate that
  observation.

`requirement-cbo-absence` depends on `e-159` and `e-167`, but nothing
links the concordance claim to that requirement. A reader of the graph
can therefore reach `e-160` without passing through the scope limit and
the absence calibration.

- **Consequence:** high. This is the single most consequential reasoning
  journey in the slice.
- **Recommendation:** add those two `depends_on` links, plus
  `requirement-cbo-absence` constrains `e-160`, and record the warrant as
  `compatibility` (speculative) until a discriminating expectation is
  mapped, which is open question "How much evidential weight may the
  Genesis/discontinuity correspondence carry?".

### E5. A grounded observation-to-hypothesis transition is cited, not modelled

`e-165` (relational invariant, a `compatibility` warrant) rests on `e-164`
(the empirical optical observation). Its warrant cites lines of the
pilot document rather than the proposition. There is no
`e-165 depends_on e-164`, so the model cannot show that a hypothesis
rests on an observation through a compatibility step. It is the only
fully grounded transition in the slice.

- **Recommendation:** add one link, `e-165 depends_on e-164`, with the
  rationale "compatibility, not entailment".

### E6. Explicit dissonance is analysed in review documents but absent from the candidate

`explicit-dissonance-review.md` works RS-D01 carefully: post-Fall onset of
animal mortality (`e-094`–`e-098`; Genesis 3:17–19, Romans 8:20) against
the conventional chronology of fossil mortality. It sets the disposition
as "explicit cross-domain dissonance, unresolved by author decision".

The assembled candidate contains `e-094` to `e-096` but **no record or
relationship** representing D01. Its dissonance vocabulary appears only in
general requirements (`requirement-rs-dissonance-refinement` and others).
A consumer could therefore present the author's position without the
recorded conflict, which is the failure the review document names.

- **Consequence:** high.
- **Recommendation:** represent D01 with existing constructs. Use one
  `Proposition` of `statement_type: unknown` for the collision interface,
  linked by `depends_on` to the author's position and to an attributed
  rival-account proposition. Link a `Question` for the further inquiry
  the document identifies.

### E7. Intentionality: truth is primary in the text, but coherence remains the stated object

`intent-rs-coherence-inquiry` reads "Truth is the ultimate orientation,
continuous pursuit is the achievable intent, and coherence is the means",
which matches the direction. Its first clause still names the pursued
object as "an increasingly coherent understanding of reality". Read alone,
the record makes coherence the end.

The book intents refine the primary intent correctly (6 `refines` links).

- **Recommendation:** a wording decision for the author, for example
  "pursue truth through an increasingly coherent understanding". The
  semantic risk is small but foundational.

### E8. Historical development is attributed but not connected

The first-edition mechanisms (vortons, closure knots, five operations,
torsional light) appear only as `e-059`, a provisional hypothesis.
Appendix B (`18-appendix-b-technical.md:58`) records that "later work did
not support" them and says where each went. The model has no
`supersedes` link, no retired state, and no record of what was learned.

Only `proposition-rs-history-admissibility-dissonance` preserves a
historical change of position, between physical impossibility and
admissibility/reachability.

- **Consequence:** medium for the book, high for the Digital Mind, which
  must learn from retired hypotheses. See OTR review O3.

### E9. Reasoning transitions are typed only by free-text rationale

The 20 proposition-level `depends_on` links carry rationales that
distinguish refinement, inference and constraint (for example "informs
the adopted interpretation without entailing it"). The relationship
itself carries no transition type, such as entailment, inductive support,
compatibility or calibration. That is acceptable for author review. A
consumer cannot distinguish entailment from compatibility without
parsing prose.

- **Recommendation:** none yet. The rationale text is adequate until E1
  and E4 are resolved. Do not add relationship types without a case where
  the distinction changes a conclusion. E4 may become that case.

## Prioritised recommendations

The aim is the fewest links that change consequential understanding:

1. **E4.** `e-160 depends_on e-158`; `e-160 depends_on e-159`;
   `requirement-cbo-absence` constrains `e-160`.
2. **E5.** `e-165 depends_on e-164`.
3. **E6.** One D01 interface proposition, with two `depends_on` links and
   one Question.
4. **E2.** An author-reviewed role-to-epistemic mapping table. Start with
   the 5 mechanism candidates, the 29 versus 13 premise split, and the 4
   model results.
5. **E1 and E3.** Distinguish admitted coherence factors from stated
   positions, and record real applicability, beginning with the
   propositions that items 1 to 3 touch.
6. **E7.** An intent wording decision.

Not recommended: bulk relationship generation across the 176 propositions,
or confidence scores of any kind, which the author has explicitly
excluded.
