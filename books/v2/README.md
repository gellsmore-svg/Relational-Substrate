# *Coherent Biblical Ontology*, second edition: working record

This directory keeps the reasoning that produced the second edition recoverable, in the order it was done:

```text
instruction → research → concept graph → architecture → drafting → review → build
```

| Stage | Artefact |
| --- | --- |
| Instruction | [`prompts/rewrite-master-prompt.md`](prompts/rewrite-master-prompt.md) and [`prompts/v2.1-follow-up-review-prompt.md`](prompts/v2.1-follow-up-review-prompt.md) (verbatim); [`prompts/prompt-history.md`](prompts/prompt-history.md) |
| v2.1 correction | [`analysis/v2.1-correction-matrix.md`](analysis/v2.1-correction-matrix.md), [`analysis/conversational-research-import-v2.md`](analysis/conversational-research-import-v2.md) (author-supplied research and its status), [`analysis/v2.1-reader-simulation-and-red-team.md`](analysis/v2.1-reader-simulation-and-red-team.md); v2.2: [`analysis/v2.2-review-record.md`](analysis/v2.2-review-record.md); v2.3: [`analysis/v2.3-review-record.md`](analysis/v2.3-review-record.md); v2.3.1: [`analysis/v2.3.1-cleanup-record.md`](analysis/v2.3.1-cleanup-record.md) and [`prompts/v2.3-final-surgical-review-prompt.md`](prompts/v2.3-final-surgical-review-prompt.md) and the v2.2 prompt [`prompts/v2.2-follow-up-review-prompt.md`](prompts/v2.2-follow-up-review-prompt.md) |
| v2.4 reader review | [`prompts/v2.4-reader-review-coherence-prompt.md`](prompts/v2.4-reader-review-coherence-prompt.md) (verbatim); [`analysis/v2.4-reader-review-constraint-record.md`](analysis/v2.4-reader-review-constraint-record.md) (constraints, preserved and reopened items, causal-formulation test, hostile-search audit); metrics in `reviews/v2.4-metrics.md`. The current ontology is Appendix E of the manuscript (`manuscript/21-appendix-e-ontology.md`) |
| v2.5 narrative-arc pass | [`analysis/v2.5-narrative-arc-record.md`](analysis/v2.5-narrative-arc-record.md) (reader, budget, constraints 15–20, placement of the Gravity/Time ontology proposals, excluded-item check, results); metrics in `reviews/v2.5-metrics.md` |
| v2.6 ontological revision | [`prompts/v2.6-ontological-revision-brief.md`](prompts/v2.6-ontological-revision-brief.md) (verbatim); [`analysis/v2.6-ontological-revision-record.md`](analysis/v2.6-ontological-revision-record.md) (reader, budget, placement, ancestry, propositions A/B/C, red-team findings, modified conclusions, validation); [`analysis/v2.6-mathematical-connections.md`](analysis/v2.6-mathematical-connections.md); [`analysis/v2.6-final-review.md`](analysis/v2.6-final-review.md) (Reviews A–G); metrics in `reviews/v2.6-metrics.md`. Chapters 8–15 became 9–16 when Chapter 8, *Organised Identity*, was inserted |
| v2.7 integration | Sources (assistant-prepared, verbatim) in [`prompts/v2.7-sources/`](prompts/v2.7-sources/); author decisions in [`analysis/v2.7-author-questions.md`](analysis/v2.7-author-questions.md) (authoritative record); Phase A: [`analysis/v2.7-integration-plan.md`](analysis/v2.7-integration-plan.md), [`analysis/v2.7-integration-ledger.md`](analysis/v2.7-integration-ledger.md), [`analysis/v2.7-correction-and-conflict-register.md`](analysis/v2.7-correction-and-conflict-register.md), [`analysis/v2.7-editorial-audit.md`](analysis/v2.7-editorial-audit.md), [`analysis/v2.7-definition-register.md`](analysis/v2.7-definition-register.md); Phase B: [`analysis/v2.7-revision-record.md`](analysis/v2.7-revision-record.md); metrics in `reviews/v2.7-baseline-metrics.md` and `reviews/v2.7-metrics.md` |
| v2.8 anticipatory coherence | [`prompts/v2.8-anticipatory-coherence-brief.md`](prompts/v2.8-anticipatory-coherence-brief.md) (verbatim); [`analysis/v2.8-integration-record.md`](analysis/v2.8-integration-record.md) (Phase A plan, changes by chapter, questions for the author); [`analysis/v2.8-coherence-assessment.md`](analysis/v2.8-coherence-assessment.md) (cross-chapter audit, adversarial review, open problems); metrics in `reviews/v2.8-metrics.md`. The tiered editions are still derived from revision 2.7 |
| v2.8.1 refinement | [`prompts/v2.8.1-refinement-brief.md`](prompts/v2.8.1-refinement-brief.md) (verbatim); [`analysis/v2.8.1-revision-record.md`](analysis/v2.8.1-revision-record.md) (change map, changes, validation); metrics in `reviews/v2.8.1-metrics.md`. The tiered editions are still derived from revision 2.7 |
| Tiered editions | [`tiers/README.md`](tiers/README.md) (reader reads, budgets, integrity set, chapter map); chapters in `tiers/<tier>/` → `tools/assemble_tiers.py` → `../coherent-biblical-ontology-<tier>.md`; covers by `tools/build_tier_covers.py`; review in [`tiers/reviews/tiers-review.md`](tiers/reviews/tiers-review.md); EPUBs by `npm run books:epub:tiers` |
| Research | [`analysis/chronology.md`](analysis/chronology.md), [`analysis/research-baseline.md`](analysis/research-baseline.md) (reduced ontology, superseded material, divergences from the brief) |
| Readability method | the project skill [`../../.claude/skills/human-book-readability/`](../../.claude/skills/human-book-readability/SKILL.md); research basis [`../../research/human-book-readability-skill-research-v1.md`](../../research/human-book-readability-skill-research-v1.md) |
| First-edition review | [`analysis/old-book-readability-review.md`](analysis/old-book-readability-review.md); metrics in `reviews/` |
| Concepts | [`analysis/concept-graph.md`](analysis/concept-graph.md), [`analysis/concept-graph.json`](analysis/concept-graph.json), [`analysis/concept-graph.mmd`](analysis/concept-graph.mmd), all generated by [`tools/build_concept_graph.py`](tools/build_concept_graph.py) |
| Reader load | [`analysis/human-context-load-map.md`](analysis/human-context-load-map.md) (chapter briefs and HCL vectors) |
| Architecture | [`analysis/architecture-candidates.md`](analysis/architecture-candidates.md), [`analysis/architecture-vector-scores.md`](analysis/architecture-vector-scores.md), [`analysis/chapter-map.json`](analysis/chapter-map.json) |
| Claims and terms | [`analysis/epistemic-register.md`](analysis/epistemic-register.md), [`analysis/source-ledger.md`](analysis/source-ledger.md), [`analysis/terminology-register.md`](analysis/terminology-register.md) |
| Manuscript | `manuscript/NN-*.md` (editable chapters) → `tools/assemble_manuscript.py` → `../coherent-biblical-ontology-second-edition.md` |
| Figures | `figures/*.svg` (sources) and `*.png` (renderings) |
| Covers | `covers/front-cover.svg`, `covers/back-cover.svg` (generated by `tools/build_covers.py`, deterministic) and their PNGs |
| Final review | [`analysis/final-readability-review.md`](analysis/final-readability-review.md), [`analysis/final-vector-review.md`](analysis/final-vector-review.md) |
| EPUB | `../epub/coherent-biblical-ontology-second-edition.epub`, built by `npm run books:epub:v2` (styles: `epub.css`; filter: `../../scripts/epub-v2.lua`) |

## Regenerating

```bash
python3 books/v2/tools/build_concept_graph.py      # concept graph, metrics, terms list
python3 books/v2/tools/assemble_manuscript.py      # manuscript from chapters
python3 .claude/skills/human-book-readability/scripts/book_metrics.py \
    books/coherent-biblical-ontology-second-edition.md \
    --terms books/v2/analysis/terms-edition2.json    # readability indicators
python3 books/v2/tools/build_covers.py             # covers (PNG rendering needs cairosvg)
npm run books:epub:v2                              # EPUB 2 build and epubcheck validation
```

Figures and covers are committed as PNG, so the EPUB build needs only `pandoc` and `epubcheck`. Re-rendering the SVGs needs `cairosvg` (for example `pip install cairosvg`).
