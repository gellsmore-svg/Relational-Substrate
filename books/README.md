# Books and Manuscripts

This directory contains the book-length manuscripts of the Relational Substrate (RS) framework.

## Included Volumes

- **relational-substrate.md** — *The Relational Substrate: A Hierarchical Ontology of Runtime Physical Reality*
  The technical volume. Detailed ontology, primitives, axioms, the transformation tier, and the numerical research record.

- **coherent-biblical-ontology-second-edition.md** — *Coherent Biblical Ontology*, **Second Edition** (November 2026; revision 2.8.1: an epistemology of knowing from inside creation, with Transmit–Carry–Receive marking the limits of empirical access, four senses of proof and one standard for every ontology; the second creative act described as a coherent repertoire of animate capability; non-emergence restated as the author's premise; and a corrected formal model. Revision 2.8: *anticipatory coherence*, the author's account of creation as one reality constituted from the beginning in view of its culmination and realised through three creative acts, read from the three places Genesis 1 uses *bara* (physical existence, macroscale integrated agency, human persons); the non-emergence principle, which admits emergence within each domain but not of one domain from another; Transmit–Carry–Receive traced across the three domains; and human anticipatory coherence proposed as an expression of the image of God, with Appendix E.11 giving the formal model. Revision 2.7: integration of the author's 31 October research conversations, adding an account of knowing (true and inferential logic, proof as warrant, error and independent convergence), succession, cadence and time, the non-material origin of matter as a theological premise, and the subjection of creation, with an editorial pass against repetition. Revision 2.6: an ontological revision fixing a working definition of *material*, comparing three propositions about matter's foundation, admitting qualitative comparison of plausibility, and adding a chapter on organised identity and the grammar of emergence. Revision 2.5 adopted the Gravity/Time ontology proposals at model scope. Appendix E is the Current Ontological Reference). *Current edition.*
  A Scripture-first account of a relational creation, rewritten from first principles around the current research: constrained possibility (admissibility and tendency), constrained stochastic actualisation, identity as preserved invariance, Transmit–Carry–Receive, emergent regularity and the place of mathematics, and the argument that a relation-first physical world matters for global coherence, while material, living, personal and spiritual categories remain distinct.
  Revised the same day as **v2.1** after an independent review against the wider research corpus. Identity (relational equivalence and provenance), T-C-R (decoupled from the calculator protocol), coordination and global coherence were corrected, and Constraint Laboratory Generations 1b and 2 were integrated. Conclusions from conversational research that is not yet in the repository are labelled as exploratory (`v2/analysis/conversational-research-import-v2.md`).
  The chapters are edited in `v2/manuscript/` and assembled into this file with `python3 books/v2/tools/assemble_manuscript.py`.

- **coherent-biblical-ontology-beginner.md**, **-intermediate.md**, **-a-level.md** — *Coherent Biblical Ontology*, tiered editions (October 2026), each derived from revision 2.7 for one reader (revisions 2.8 and 2.8.1 have not yet been propagated to them): Beginner (about 9,800 words, from about age 12), Intermediate (about 17,600 words, replacing the earlier GCSE edition) and A-level (about 22,800 words, with a status table). Revision 2.7 itself serves as the bachelor's level. They replace the May 2026 tier drafts, which were built on the first-edition framework. Chapters are edited in `v2/tiers/<tier>/` and assembled with `python3 books/v2/tools/assemble_tiers.py`; see [`v2/tiers/README.md`](v2/tiers/README.md).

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
- `coherent-biblical-ontology-beginner.epub`, `-intermediate.epub`, `-a-level.epub` (tiered editions, with front covers)
- `coherent-biblical-ontology.epub` (first edition)
- `relational-substrate.epub`

The revision 2.8.1 second-edition EPUB was built with the same pandoc command and checked for package structure and well-formed XHTML, but `epubcheck` was not available in the environment that built it; run `npm run books:epub:v2` to rebuild and validate it before release. Rebuild and validate all of them with `npm run books:epub`, only the second edition with `npm run books:epub:v2`, or only the tiered editions with `npm run books:epub:tiers`. `pandoc` and `epubcheck` are required. The second-edition and tiered builds refuse to run if their assembled manuscripts are out of date.

Companion volumes exist in draft form elsewhere in the workspace (the general volume *A Coherent World*, and the devotional *How to Hug the Right Tree*) and may be added here in the future.

A free electronic edition is referenced in each manuscript (see the project site, <https://relational-substrate.blogspot.com/>).
