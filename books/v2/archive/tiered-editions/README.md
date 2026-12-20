# Retired: the tiered editions of *Coherent Biblical Ontology*

> **Not maintained, and not a statement of the current model.** On 19 December 2026 the author retired the Beginner, Intermediate and A-level editions ([issue #35](https://github.com/gellsmore-svg/Relational-Substrate/issues/35)). *Coherent Biblical Ontology* is now one book, the full second edition, edited in `books/v2/manuscript/`.
>
> These are the last sources, frozen as they stood after revision 2.9.1 and the correction that Paul does count the heavens. Later changes to the book are not carried into them. The assembled manuscripts and EPUBs are in Git history at commit `1415d10`. One file remains at its old path, `books/coherent-biblical-ontology-a-level.md`: a notice with the table of claims that the project's model cites. The build commands below no longer exist. The text from here on is the record as it was, and its present tense is that of December 2026. Paths are as they were when the files stood in `books/v2/tiers/`.


Three shorter editions derived from the second edition. They were first written from revision 2.7 (October 2026), brought up to revision 2.8.2 in December 2026, then to revision 2.9, and to revision 2.9.1 (19 December 2026). The source of truth is `books/v2/manuscript/` together with its governance record, Appendix E (`23-appendix-e-ontology.md`). Revision 2.7 itself serves as the bachelor's tier. Nothing in a tier may claim more, or claim it more firmly, than the source does. If a tier and the source disagree, the source wins and the tier is regenerated.

These replace the May 2026 tier files in `~/RS-claude/` (Beginner v1, GCSE v2, A-level v2, Bachelor's v2). Those were built on the first-edition framework: the ontological stack, the transformation tier, matter as settled "knots" and the vorton taught as fact. None of that framework is carried over.

Method: the `narrative-arc` skill (one reader role per tier, budget set before drafting, integrity set kept through scoping), `before-the-message` (per-phrase recipient check; scoring loop on openings, closes and heavy passages) and `human-book-readability` (review in [`reviews/`](reviews/)).

## Reader reads and budgets

| Tier | Reader | Already knows | Next step | Budget (main path) | Load |
| --- | --- | --- | --- | --- | --- |
| **Beginner** | A curious reader of about 12 upwards, or an adult new to both philosophy and theology; may know some Bible stories | Everyday experience; little science; no technical vocabulary | *Understand* the big picture well enough to explain it to someone else | 9,000 words (about 45 minutes) | Low: at most two new ideas per section, each tied to something seen or handled |
| **Intermediate** (replaces GCSE) | A student of about 14 to 16, or an adult with school science, reading carefully, perhaps for RE or a study group | School science (atoms, energy, light, probability with coins and dice); basic Bible familiarity | *Understand and discuss*: follow the argument, say what kind of claim each part is, and ask good questions of it | 16,000 words (about 80 minutes) | Low to medium: at most three new terms per section, each defined and recapped |
| **A-level** | A student of about 16 to 18 in philosophy, RE or physics, or an adult comfortable with structured argument | Some philosophy of religion or science; comfortable with definitions and objections | *Evaluate*: identify premises, statuses and objections, and decide what to make of the case; be ready for the full edition | 22,000 words (about 110 minutes), plus an on-demand status table | Medium: technical terms used, always defined at first use; at most four interacting new ideas in a passage |

Budgets allow ±10%. Read-time is at 200 words a minute.

**Update for revision 2.8.2.** The author's "Readability Over Compression" direction (`../prompts/v2.8.2-readability-direction.md`) sets aside length budgets as measures of success. For the tiers, the budgets above are kept as *guidance on depth*: each tier stays shorter and simpler than the one above it, but none is cut to meet a number. After the 2.8.2 update the tiers are about 11,000 (Beginner), 20,400 (Intermediate) and 28,000 (A-level) words.

**Update for revision 2.9.** Revision 2.9 added two chapters to the second edition: Chapter 16, *Conformed to the Image of His Son* (divine ontological intent), and Chapter 17, *Light Out of Darkness* (light, representation and darkness). The old closing chapter became Chapter 18. Each tier gains two matching chapters: Intermediate and A-level as 16 and 17, keeping the source's numbering, and Beginner as 12 (*Becoming Like Jesus*) and 13 (*Light and Darkness*), with *Putting It Together* now 14. The 2.9 changes to source Chapters 1, 2, 6, 12, 14, 15 and 18 are carried into the corresponding tier chapters at each tier's depth, and the A-level status table gains a 2.9 section with a maturity column. Revision 2.9 also introduced **maturity** beside status (author-adopted, author candidate, proposed). Intermediate and A-level use those terms; Beginner says "new idea, still being checked". After the 2.9 update the tiers are about 14,300 (Beginner), 26,800 (Intermediate) and 37,600 (A-level, including a 2,000-word status table) words. The 2.9 review is a section of [`reviews/tiers-review.md`](reviews/tiers-review.md).

**Update for revision 2.9.1.** The author's written review of 2.9 refined both new chapters, and the tiers follow the source. Each tier now presents a changed life as a substantive witness in its own right, working with faith through hearing and not in tension with it. Each adds the consolidation and expansion of hope, and keeps seven concepts of darkness apart, restoring the author's hypothesis of an underlying non-manifest state and leaving rest as its characteristic unresolved rather than rejected. Each also corrects two slips about darkness around God, adds the hypothesis that divine covering veils God's glory for creatures, distinguishes the referents of "heaven", and narrows the "true" discriminator. Integrity items I26 and I29 are revised and I32 to I35 added. The tiers are now about 14,900 (Beginner), 28,300 (Intermediate) and 39,600 (A-level, including a 2,300-word status table) words. The 2.9.1 review is the last section of the review file.

## Integrity set

Every tier must carry each item below, in its own reader's language. Scoping may simplify or omit illustrations and secondary terms. It may not drop any of these, because each is a risk, assumption, uncertainty or constraint the reader owns. The column shows where each lands.

| Id | Item (Appendix E source) | Beginner | Intermediate | A-level |
| --- | --- | --- | --- | --- |
| I1 | Scripture first; the Relational Substrate is a modern proposal Scripture never mentions, and is never presented as biblical teaching (four relations between Scripture and proposal) | Ch 1 | Ch 1 | Ch 1 |
| I2 | Creator and creature: the substrate, if it exists, is a creature; not God, not a mind, not a soul | Ch 1, 3 | Ch 1, 3 | Ch 1, 3 |
| I3 | Categories are distinct; likeness of form is not sameness of kind; an act and its moral reality are connected, not identical | Ch 1, 8 | Ch 1, 10, 12 | Ch 1, 10, 12 |
| I4 | Describing behaviour is not knowing what a thing is; mathematics describes reality without being it | Ch 2, 5 | Ch 2, 9 | Ch 2, 9 |
| I5 | Kinds of claim are labelled; the Relational Substrate is a hypothesis; models show what is possible, not what nature does; coherence is not truth | Before you begin, Ch 2, 14 | Ch 2, 18 | Ch 2, 18, status table |
| I6 | *That* matter has a non-material foundation is the author's theological premise; *how* is a hypothesis, and no mechanism has been shown | Ch 3 | Ch 3, 6 | Ch 3, 6 |
| I7 | Chance is constrained, not lawless; whether nature is chancy at bottom is contested; the openness concerns created determination, not God's knowledge; constrained chance is not freedom | Ch 5, 9 | Ch 5, 13 | Ch 5, 13 |
| I8 | Purpose belongs to the Creator; the substrate intends nothing; God is not confined to it | Ch 4 | Ch 4 | Ch 4 |
| I9 | Same kind is not same individual; resurrection is God's act, not reconstruction | Ch 6, 11 | Ch 6, 15 | Ch 6, 15 |
| I10 | Physically possible, within one's power, and right are three different questions | Ch 9 | Ch 13 | Ch 13 |
| I11 | Corruption is parasitic; limitation is not corruption; the subjection of creation is God's act; the realignment reading and post-Fall animal death are the author's interpretation; the fossil-record conflict is named and left open | Ch 10 | Ch 14 | Ch 14, 15 |
| I12 | Restoration is God's act; evil was not necessary | Ch 11 | Ch 15 | Ch 15 |
| I13 | What would count against the proposal, and where it is hardest pressed (entanglement, gravity's clocks, matter's emergence unexplained, stochasticity hard to test) | Ch 14 | Ch 9 | Ch 9 |
| I14 | The Relational Substrate does not explain consciousness | Ch 8 | Ch 12 | Ch 12 |
| I15 | Earlier mechanisms (knots, the vorton) are candidates only and are not relied on | Before you begin | About this edition | About this edition, status table |
| I16 | Coherence is tested both ways: the familiar metaphysics of physics is a proposal too | Ch 2 | Ch 2 | Ch 2 |
| I17 | (2.8) *Bara* marks three creative acts on the author's reading; the Hebrew is consistent with it and does not entail it; anticipatory coherence is the author's premise, not retrocausal | Ch 1 | Ch 1 | Ch 1, 4 |
| I18 | (2.8) Non-emergence: emergence is welcomed within domains; the defining capabilities of later domains were introduced, on the author's premise; operation and formation are not origin | Ch 4, 8 | Ch 4, 10 | Ch 4, 10 |
| I19 | (2.8.1–2.8.2) Knowing from inside creation; proof is not strong evidence; evidential symmetry; absence counts only under three conditions | Ch 2 | Ch 2 | Ch 2 |
| I20 | (2.8.2) Laboratory organisational novelty is uncomfortable for the author's position and shows no agency; no account observes sufficiency | Ch 8 | Ch 10, 11 | Ch 10, 11, 18 |
| I21 | (2.8.2) Propagation, retention, transduction; stopped light shows a pattern surviving a change of carrier without establishing RS or information without embodiment | Ch 7 | Ch 7 | Ch 7 |
| I22 | (2.8.2) Personhood is never a test of performance | Ch 8 | Ch 12 | Ch 12 |
| I23 | (2.9) Maturity is labelled separately from status, and inclusion is not adoption; truth governs the purpose of inquiry and coherence its pursuit; what is currently inaccessible is not thereby intrinsically inaccessible | Front, Ch 2, 12, 13, 14 | Front, Ch 2 | Front, Ch 2, status table |
| I24 | (2.9) God's stated purpose is conformity to the image of his Son; how predestination operates is left open; humanity is made *in* the image and Christ *is* the image, so the creature never becomes God | Ch 12 | Ch 16 | Ch 16 |
| I25 | (2.9) New birth and transformation belong to the spiritual order, not the substrate; ontological healing promises no physical cure and claims no mechanism | Ch 12 | Ch 16 | Ch 16 |
| I26 | (2.9; revised 2.9.1) The six principles of witness are proposed; a changed life is a witness in its own right and is complementary to faith through hearing (Romans 10:17), never replacing the word; recognition is not saving faith; transformation never transmits regeneration; Scripture's truth does not depend on anyone's witness | Ch 12 | Ch 16 | Ch 16 |
| I27 | (2.9) In Romans 5 hope rests on God's love already given, not on endurance; suffering is not good in itself; endurance never means remaining in harm | Ch 12 | Ch 16 | Ch 16 |
| I28 | (2.9) 2 Corinthians 4:6's correspondence is explicit; light as a *designed* representation is a hypothesis language cannot settle; Hebrews 8:5 is a precedent, not a proof of universal design; relations across categories are kept apart and none is inferred from another | Ch 13 (six relations not named) | Ch 17 | Ch 17 |
| I29 | (2.9; revised 2.9.1) Darkness is not evil as such, not nothing and not a substance; seven concepts are kept apart and not conflated; the author's hypothesis of an underlying non-manifest state, and rest as its characteristic, are unresolved, neither adopted nor rejected; non-manifestation is promising, not asserted at every level, with a hard case (Exodus 10:21); "non-manifest" always names its category | Ch 13 | Ch 17 | Ch 17 |
| I30 | (2.9) Genesis 1:3 is the manifestation of light belonging to B1 (author's reading), and how is open; limits of creaturely knowledge may be located, B1 the candidate region, with the atom as a warning | Ch 13, 14 | Ch 1, 17, 18 | Ch 1, 17, 18 |
| I31 | (2.9) Ed's Hebrew findings constrain the book and not the reverse; Ed's Greek study has not been done, so claims depending on it stay hypotheses | Ch 13 (consequence only: "still being checked") | Ch 17 | Ch 17 |
| I32 | (2.9.1) Observational equivalence is not ontological equivalence; lack of direct discrimination justifies neither adoption nor rejection | Ch 13 (consequence: "doesn't make it wrong, or right") | Ch 2, 17 | Ch 2, 17 |
| I33 | (2.9.1) Divine covering as the veiling of God's glory is a hypothesis; it never diminishes God's glory; darkness around God and none in him are not contradictory | Ch 13 | Ch 17 | Ch 17 |
| I34 | (2.9.1) Consolidation and expansion of hope are proposed, not automatic or universal; capacity to receive is never earning; growth of hope is not fulfilment | Ch 12 | Ch 16 | Ch 16 |
| I35 | (2.9.1) "Heaven" has several referents; the substrate is not heaven; no heaven contains God; the third heaven as God's dwelling is an interpretation | Ch 13 | Ch 17 | Ch 17 |

## Chapter map

Each tier follows the source's own order. The intermediate and A-level tiers keep its eighteen chapters, so a reader moving up a tier finds the same arc at greater depth. The beginner tier merges them into fourteen.

| Source (2.7; 2.8.2 and 2.9 additions placed in the same chapters; numbering from 2.9) | Beginner | Intermediate | A-level |
| --- | --- | --- | --- |
| Preface | Before you begin | Before you begin | Preface |
| 1 Scripture and the world | 1 | 1 | 1 |
| 2 How we know | 2 | 2 | 2 |
| 3 Relation before things | 3 | 3 | 3 |
| 4 What can be | 4 | 4 | 4 |
| 5 Constrained chance | 5 (with 9's regularity) | 5 | 5 |
| 6 Identity through change | 6 | 6 | 6 |
| 7 Transmit, carry, receive | 7 (with 8's music and dodo) | 7 | 7 |
| 8 Organised identity | 7 | 8 | 8 |
| 9 Regularity and mathematics | 5 | 9 | 9 |
| 10 Why relation matters | 9 (promise), 14 | 10 | 10 |
| 11 Life | 8 | 11 | 11 |
| 12 Dust, breath, person | 8 | 12 | 12 |
| 13 What is allowed | 9 | 13 | 13 |
| 14 Corruption | 10 | 14 | 14 |
| 15 Restoration | 11 | 15 | 15 |
| 16 Conformed to the image of his Son (2.9) | 12 | 16 | 16 |
| 17 Light out of darkness (2.9) | 13 | 17 | 17 |
| 18 One world, many kinds | 14 | 18 | 18 |
| Appendix E | (folded into Ch 14) | (folded into Ch 18) | Status of the main claims |

## What each tier leaves out, and why

**Beginner.** Omits the formal labels (T0, T1, T-C-R as an abbreviation, A/B/C), the six layers of knowing, local/regional/global coherence as named scopes, comparative probability, invariants, causal states, provenance as a term, identity organiser and coherer, the grammar of emergence, coordination, the Gravity/Time models, the serious alternative ontologies, true and inferential logic, and the cadence vocabulary. Each is either a refinement the beginner's next step does not need or a technical bridge whose *consequence* is kept in plain words: for example, "same kind is not the same one" carries the equivalence/individual distinction, and "the stone carries its history" carries provenance and memory.

**Intermediate.** Keeps the arc and most named distinctions at one level of depth. Omits T0/T1 labels, explicit and implicit constraints as terms, Barandes's indivisible processes, causal states, the laser and synergetics, the quantum field theory distinctions, the serious alternative ontologies by name, the formal definitions of true and inferential logic, proof and coherence factor, the grounding regress, and the Gravity/Time models beyond one sentence.

**A-level.** Keeps every named distinction the argument needs. Omits research-history detail (dates of model generations, the metal-fatigue study's specifics beyond its lesson), most literary illustration, and Appendices A to D, to which it points.

**Revision 2.9, all tiers.** *Beginner* keeps the arc of both new chapters but omits the Greek glosses, the restoration/new creation/adoption question by name, *theosis*, the hidden-years discussion beyond one sentence, Malachi 4:2, the six relations by name, Ezekiel, the fourth-day "givers of light", the interface candidate as a named hypothesis, and the four marks of maturing understanding. Each consequence it needs is kept in plain words (for example "darkness hides things from us, but nothing from God"). *Intermediate* keeps every principle, candidate and relation, with fewer texts quoted in full, and omits the Greek glosses, *theosis* by name, the Vilna Gaon and the four marks. *A-level* keeps everything the argument needs, including the "true" discriminator, both strengths of designed representation and the full status apparatus, and leaves the record-level detail (model record identifiers and the traceability register) to Appendix E.13 of the full edition.

## Build

- Chapters: `books/v2/tiers/<tier>/NN-*.md`.
- Assemble: `python3 books/v2/tools/assemble_tiers.py` writes `books/coherent-biblical-ontology-<tier>.md`; `--check` fails if any is stale.
- Covers: `books/v2/tools/build_tier_covers.py` writes `books/v2/tiers/covers/<tier>-front.{svg,png}`.
- EPUBs: `npm run books:epub:tiers` builds and checks `books/epub/coherent-biblical-ontology-<tier>.epub`. Each EPUB opens with a "This Edition" page naming its revision (from the front matter; `scripts/epub-v2.lua`).
- Scripture: `python3 -I books/v2/tools/check_kjv_quotes.py <pg10.txt> books/v2/tiers/*/*.md` (Project Gutenberg eBook #10, supplied by the caller).
- Review: [`reviews/tiers-review.md`](reviews/tiers-review.md).

(The Build and Outcome sections were accidentally dropped from this file by an editing error in revision 2.9 and are restored in 2.9.1.)

## Outcome

| Tier | Revision 2.7 (first build) | Revision 2.8.2 | Revision 2.9.1 |
| --- | --- | --- | --- |
| Beginner | 9,798 words (49 min) | about 11,000 | about 14,900 |
| Intermediate | 17,598 words (88 min) | about 20,400 | about 28,300 |
| A-level | 22,829 words, plus 782-word status table (114 min) | about 28,000 | about 39,600, including a 2,300-word status table |

Under the author's readability direction (2.8.2) the budgets are guidance on depth, not limits; each tier remains shorter and simpler than the one above it. After the 2.9.1 update all thirty-five integrity items are present in every tier (I28, I31 and I32 at Beginner in consequence only). Every block-quoted Scripture passage in the tiers checks against the KJV with no mismatches, and all three EPUBs pass epubcheck with no messages. Open judgments for the author are in the review's ranked revisions (ranks 5, 6, 9, 10, 14).

