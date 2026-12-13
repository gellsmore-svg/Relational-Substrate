# The apparent memory depends on when you look

[Chapter 6](https://github.com/gellsmore-svg/Relational-Substrate/blob/d2084057006cc8cea61c244f848b9e74996c8a9a/books/v2/manuscript/06-identity-through-change.md#L84-L90) uses the example of observing the pairs but not their three-way relation. [Generation 3c](https://github.com/gellsmore-svg/Relational-Substrate/blob/d2084057006cc8cea61c244f848b9e74996c8a9a/constraint-lab/reports/generation-003c-memory-clock-refinement.md#L26-L34) keeps the original model and changes when the observer samples it. The full-state rule still depends on the current state alone.

| Samples taken | Rows with apparent memory | What differs |
|---|---:|---|
| After every event | 5,250 / 7,385 | A triad-only event looks like a repeated pair state. |
| Only after a pair changes | 2,886 / 7,385 | Those repetitions are skipped. Previous visible pair states still help for these rows. |

I verified the frozen table's SHA-256 against the report and recounted all rows, without rerunning the simulation. The 2,364 rows that lose the signal have no pair-jump dependence. Another 64 rows have different conditional pair-jump laws in the kernel but no positive stationary memory on either clock: the dynamics do not visit both contrasting slices with positive stationary weight. The observation clock, the conditional rule and what the process actually visits answer different questions.

**Worked example.** In the reported triad-only formation reference, the all-event memory statistic is 81/1288, but the pair-event statistic is zero. If the observer sees every event, even a repeat can convey information about the unobserved part of the state. If the observer records only pair changes, this example supplies no evidence that the order of visible pair jumps has acquired memory. That does not make the first statistic wrong. It limits what it measures.

This is a reanalysis of the same model, not independent empirical confirmation. It adds no physical clock, no history register and no warrant for the book's ontological hypothesis about physical memory. The manuscript's 5,250 figure is supported for its original statistic; the scope qualification is staged in the review model, not applied to book text.
