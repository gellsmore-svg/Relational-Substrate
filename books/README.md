# Books and Manuscripts

This directory contains the book-length manuscripts of the Relational Substrate (RS) framework.

## Included Volumes

*Coherent Biblical Ontology* is maintained as **one book**, the full second edition. The Beginner, Intermediate and A-level editions were retired by the author on 19 December 2026 ([issue #35](https://github.com/gellsmore-svg/Relational-Substrate/issues/35)); their last sources are kept, unmaintained, in [`v2/archive/tiered-editions/`](v2/archive/tiered-editions/README.md).

- **relational-substrate.md** — *The Relational Substrate: A Hierarchical Ontology of Runtime Physical Reality*
  The technical volume. Detailed ontology, primitives, axioms, the transformation tier, and the numerical research record.

- **coherent-biblical-ontology-second-edition.md** — *Coherent Biblical Ontology*, **Second Edition** (December 2026; revision 2.9.5: the author's positive ontology of darkness is restored, receiver-level illumination is separated from ontology, the privation account receives no corpus or credential privilege, and the developed argument moves from Chapter 1 to Chapter 17; see `v2/analysis/v2.9.5-revision-record.md`. Revision 2.9.4: publication authority is separated from epistemic status, the redundant maturity/approval axis is retired, and author-directed IOMR content is treated as authorised for publication; see `v2/analysis/v2.9.4-revision-record.md`. Revision 2.9.3: an editorial revision that explains each distinction where the reader first needs it and brings it back where later chapters depend on it, changing no claim; see `v2/analysis/v2.9.3-revision-record.md`. Revision 2.9.2: corrections after a review of the whole book; see `v2/analysis/v2.9.2-revision-record.md`. Revisions 2.9 and 2.9.1: two new chapters, on conformity to the image of the Son and on light and darkness, under the author's living publication policy, refined after the author's review. Revision 2.8.1: an epistemology of knowing from inside creation, with Transmit–Carry–Receive marking the limits of empirical access, four senses of proof and one standard for every ontology; the second creative act described as a coherent repertoire of animate capability; non-emergence restated as the author's premise; and a corrected formal model. Revision 2.8: *anticipatory coherence*, the author's account of creation as one reality constituted from the beginning in view of its culmination and realised through three creative acts, read from the three places Genesis 1 uses *bara* (physical existence, macroscale integrated agency, human persons); the non-emergence principle, which admits emergence within each domain but not of one domain from another; Transmit–Carry–Receive traced across the three domains; and human anticipatory coherence proposed as an expression of the image of God, with Appendix E.11 giving the formal model. Revision 2.7: integration of the author's 31 October research conversations, adding an account of knowing (true and inferential logic, proof as warrant, error and independent convergence), succession, cadence and time, the non-material origin of matter as a theological premise, and the subjection of creation, with an editorial pass against repetition. Revision 2.6: an ontological revision fixing a working definition of *material*, comparing three propositions about matter's foundation, admitting qualitative comparison of plausibility, and adding a chapter on organised identity and the grammar of emergence. Revision 2.5 adopted the Gravity/Time ontology proposals at model scope. Appendix E is the Current Ontological Reference). *Current edition.*
  A Scripture-first account of a relational creation, rewritten from first principles around the current research: constrained possibility (admissibility and tendency), constrained stochastic actualisation, identity as preserved invariance, Transmit–Carry–Receive, emergent regularity and the place of mathematics, and the argument that a relation-first physical world matters for global coherence, while material, living, personal and spiritual categories remain distinct.
  Revised the same day as **v2.1** after an independent review against the wider research corpus. Identity (relational equivalence and provenance), T-C-R (decoupled from the calculator protocol), coordination and global coherence were corrected, and Constraint Laboratory Generations 1b and 2 were integrated. Conclusions from conversational research that is not yet in the repository are labelled as exploratory (`v2/analysis/conversational-research-import-v2.md`).
  The chapters are edited in `v2/manuscript/` and assembled into this file with `python3 books/v2/tools/assemble_manuscript.py`.

- **coherent-biblical-ontology-bachelors.md** — *Coherent Biblical Ontology*, first edition (master draft v3, August 2026). *Preserved as the historical baseline.*
  Its theological chapters remain largely sound and much of their substance is carried into the second edition. Its physical chapters present mechanisms (closure knots, a closed five-operation set, torsional light) that later research did not support, and it predates the stochastic and T-C-R work. See `v2/analysis/research-baseline.md` for what changed and why.

## Editions at a glance

| | First edition | Second edition |
| --- | --- | --- |
| Physical ontology | proposed mechanisms stated as ontology | relation, constrained possibility, constrained chance, invariance, T-C-R, regularity, each with its evidential status |
| Method | coherence chapters added late | description versus ontology and levels of claim set out before any physical claim; "not an empirical proof" stated plainly |
| Other worldviews | foreclosure lists throughout | one appendix, "Points of Divergence" |
| Material versus spiritual | stated | defended at every crossing (structural analogy is not ontological identity) |

## The second-edition working record (`v2/`)

The reasoning behind the second edition is kept so the work can be inspected and continued: research chronology and baseline, concept graph (generated, with centrality analysis), human-context-load map, architecture candidates and scores, epistemic register, source ledger, readability reviews, final vector review, the initiating prompt and prompt history, figures and cover sources. Start with [`v2/README.md`](v2/README.md).

## EPUB Editions

Validated EPUB 2 editions are published in [`epub/`](epub/):

- `coherent-biblical-ontology-second-edition.epub` (with front cover, figures and back cover)
- `coherent-biblical-ontology.epub` (first edition)
- `relational-substrate.epub`

Rebuild and validate all of them with `npm run books:epub`, or only the second edition with `npm run books:epub:v2`. `pandoc` and `epubcheck` are required. The second-edition build refuses to run if its assembled manuscript is out of date.

Companion volumes exist in draft form elsewhere in the workspace (the general volume *A Coherent World*, and the devotional *How to Hug the Right Tree*) and may be added here in the future.

A free electronic edition is referenced in each manuscript (see the project site, <https://relational-substrate.blogspot.com/>).
