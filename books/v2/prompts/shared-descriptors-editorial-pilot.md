# CBO editorial rewrite for shared descriptors and reader load

## Task

Explain *Coherent Biblical Ontology* with the least effort the intended reader needs to follow and assess its argument. Evaluate the **whole reading arc**, then **rewrite the chapter sources across the opening, middle and close**. Test how ideas accumulate through neighbouring chapters, how they carry through changes of subject, and how the later argument pays off distinctions the reader learnt much earlier.

Record the exact manuscript revision and commit used. At the time of this brief, [PR #36](https://github.com/gellsmore-svg/Relational-Substrate/pull/36) contains the 2.9.2 candidate. Use it if it is still the current candidate, or use its verified successor. Create a separate editorial branch from that manuscript revision. Read the author direction and the reader profile in that edition's preface. Use the [existing concept graph](../analysis/concept-graph.md) and [narrative revision record](../analysis/v2.5-narrative-arc-record.md) as starting points.

## Scope and deliverables

1. **Map the whole reading path.** Read the preface through the conclusion in order. For every chapter, record its main gain for the reader, the earlier understanding it depends on, and what it sets up or pays off. Trace recurring, consequential descriptors across all chapters that use them. Use the appendices and glossary where they carry evidence, qualifications or definitions. Start with light, darkness and manifestation across Chapters 1 and 17. Add other descriptor families that materially affect the arc, including at least one that connects the opening, middle and close.
2. **Rewrite substantial connected stretches.** Start with Chapters **1–3, 6–8 and 14–18**. These blocks let you test both adjacent handoffs and long-distance returns. Adapt the blocks if the map shows better places to test the actual dependencies, with comparable coverage across the book. Edit the chapter source files in `books/v2/manuscript/` and read each revised block in sequence with the chapter on either side. Make changes at the scale the problem demands, including chapter openings and closes, section order, where a distinction is first taught, and where an earlier idea is brought back to do new work.
3. **Follow dependencies beyond those blocks.** If a change moves the first teaching of a descriptor, check and revise every affected use. Follow clusters of repetition or premature explanation across chapter boundaries. Extend the rewrite to the whole book when the map shows that is needed for the reading arc to work. Record what drove the final scope and which chapters were revised.
4. **Deliver the rewritten manuscript and its evidence.** Commit the edited chapter sources and regenerate the assembled manuscript. Put the book-level map, descriptor decisions, representative before-and-after passages, scope decisions and verification evidence in `books/v2/analysis/shared-descriptors-editorial-pilot.md`. Submit the editorial branch for author review.

## Handoff between the writing skills

**Narrative Arc** decides what the reader needs to understand and where in the book to teach it. Keep the existing sequence of conceptual units of value (CUVs) in view. Give a recurring descriptor one identity in the editorial map and link it to each CUV it helps explain. A descriptor can be a claim, distinction, inferential step or example. Map at the smallest level that changes an editorial decision. Record what each CUV needs from the descriptor and whether the relevant passage should assume, cue, teach, reinforce or develop it.

**Before the Message** turns those decisions into prose. Make the new claim or inference easy to find. A cue can be a familiar image, a short reminder or a specific reference to an earlier passage. Use a recognisable term where it helps the reader retrieve the exact detail. When returning to a pivotal idea, use a fresh application, implication, example or question with a clear purpose. Vary the reader's encounter with the idea and use fuller explanations where the reasoning warrants them.

Use the installed skills if available. The roles above specify the handoff for this rewrite. The editorial report should identify which additions belong in each skill and what evidence supports promoting them to reusable instructions.

## Proposed CBO IOMR entry

| Element | Text |
| --- | --- |
| Intent | Explain CBO with the least effort the intended reader needs to follow and assess its argument. |
| Outcome | The manuscript makes each new claim, distinction or inference identifiable. When a later passage depends on earlier material, it supplies the explanation or cue needed for its current step. Deliberate reinforcement of a pivotal idea has an identifiable purpose. The editorial map anchors those decisions to inspectable passages. |
| Process | Define the intended reader's likely prior knowledge. Sequence the CUVs and identify shared descriptors. At each mapped use, inspect where the exact detail was previously explained, cued or applied. Assess its importance to the book and its criticality to the current reasoning. Choose the treatment and read the revised manuscript through the adjacent transitions and later returns. |
| Requirements | Record likely prior knowledge, relevant earlier encounters, the descriptor's importance to the book, and the work it does at each mapped use. Use the least explanation that serves that purpose. Give pivotal ideas purposeful returns in varied contexts. Keep essential reminders in the main prose and provide precise routes back for optional refreshers when useful. Preserve the reasoning, evidence, qualifications, claim status and accuracy of Scripture quotations. |

## Map and editorial decisions

Use one row per consequential occurrence. Reuse the descriptor ID whenever the same piece of information appears under another CUV.

| Descriptor ID and exact idea | CUV and passage anchor | Likely knowledge before the book and grounds | Earlier encounters and likely recall here | Importance to the book | Criticality to this step | What the passage adds | Treatment and rationale |
| --- | --- | --- | --- | --- | --- | --- | --- |

- Judge familiarity for the declared audience using qualitative labels such as likely, mixed and unlikely. Give a short reason. Recognising a term and knowing the precise distinction an inference requires are different observations.
- Record earlier encounters in reading order. Track when the detail was taught, when it was last meaningfully used and how much intervened. Count mentions, cues and explanations by their actual function. Use distance as evidence for a reminder.
- Assess importance and local criticality independently. Identify the inference, qualification or intended reinforcement that would suffer if the explanation were removed. Use the few pivotal ideas as candidates for repeated encounters in varied contexts. Decide the amount of explanation at each encounter from its purpose and likely familiarity.
- Check where the book re-explains a descriptor shared by several CUVs, explains a payoff before the reader needs it, or gives supporting material the same emphasis as the main advance. Record which causes the manuscript supports and where the effect crosses chapter boundaries.

## Give readers a route back

A book has to anticipate what a reader is likely to remember at the point of use. Plan this in the map before drafting. When a previous distinction is essential to the current inference, put the cue or the necessary part of the explanation in the main prose so the argument can be followed on a continuous read.

When a reader may benefit from a fuller reminder, especially after a long gap, use a short footnote with the exact earlier chapter and section. Include enough of the original distinction to orient the reader and give a direct link where the edition supports it. If the only useful help is a pointer, a concise cross-reference can do the job. Choose placement so readers who remember can keep going and readers who want to refresh their memory can find the explanation without searching. Record this decision under treatment and rationale.

## Verification

1. **Read the assembled book in order.** Compare the revised arc with the baseline from the preface through the conclusion. In the report, demonstrate an improved adjacent handoff, a long-distance return after intervening chapters, and a thread that develops from opening through middle to close. For each, show what the reader has already encountered, what the revised passage asks them to understand, and where the argument goes next. Include enough surrounding prose to assess the transition.
2. **Check meaning and continuity.** Trace every affected inference to the evidence, prerequisite or earlier explanation it relies on. Verify the meaning, degree of certainty, qualifications, claim status, citations and retained KJV quotations against the chosen revision. Check footnotes and cross-references after moving or cutting material. Demonstrate a long-distance return that remains intelligible in the main prose and gives the reader a precise route back for optional detail where warranted. Verify the target in the assembled manuscript and test navigation in the EPUB when built. Document gaps in the baseline that the editorial rewrite exposes.
3. **Run the baseline's applicable book checks.** Verify the regenerated assembly, concept graph, model-to-manuscript register and quotations using the commands documented for the chosen revision. Update derived outputs and anchors as required by the edits. Report exact commands and results, including any checks that could not run.
4. **Review the editorial result.** Show which repetitions were removed or reduced to cues, which returns deserved more room, and which ideas were moved to strengthen a later payoff. Present judgements about reader effort as editorial assessments grounded in the passages. Report remaining trade-offs and proposed additions to the existing skills. Treat the IOMR wording as a proposal for author review.
