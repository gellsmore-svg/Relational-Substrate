# Readability review: the three tiered editions (October 2026)

Method: the `human-book-readability` skill, with metrics from `.claude/skills/human-book-readability/scripts/book_metrics.py` run against each assembled tier using `analysis/terms-edition2.json`. Metrics are evidence, not verdicts. Reader profiles and budgets are in [`../README.md`](../README.md). Source of truth: revision 2.7 (`books/v2/manuscript/`, Appendix E).

## Outcome against budget

Prose words exclude Markdown markup. Read-time is at 200 words a minute.

| Tier | Budget | Main path | Read-time | On demand | Within ±10% |
| --- | --- | --- | --- | --- | --- |
| Beginner | 9,000 | 9,798 | 49 min | none | yes (+8.9%) |
| Intermediate | 16,000 | 17,598 | 88 min | none | yes (+10.0%, at the ceiling) |
| A-level | 22,000 | 22,829 | 114 min | status table, 782 | yes (+3.8%) |

All three first drafts overran (Beginner by 20%, Intermediate by 18%). They were compressed by cutting recaps to three bullets, removing restated illustrations, and dropping one section the Intermediate reader does not need (created runtime order, kept at A-level). No integrity item was cut.

## Integrity set

All sixteen items in the README's integrity table were checked by phrase search in each assembled tier, and confirmed by reading where the search was inconclusive. All are present in all three tiers. The items most at risk of being softened in a short edition were kept explicitly:

- **I6**, matter's non-material foundation as premise versus hypothesis;
- **I7**, openness concerning created determination, not divine knowledge (the c5fda91 clarification);
- **I11**, the fossil-record conflict named and left open.

## Metric summary

Measured on the assembled drafts before the review fixes below; the fixes shortened sentences and did not add terms.

| Indicator | Beginner | Intermediate | A-level |
| --- | --- | --- | --- |
| Mean sentence length (range across chapters) | 10.5 to 17.0 | 11.3 to 17.3 | 16.1 to 21.9 |
| Sentences over 40 words (whole book) | 3 | 3 | 33 (many are list or caption artefacts; see below) |
| Flesch* (range) | 75 to 85 | 55 to 68 | 20 to 48 |
| Em dashes | 0 | 0 | 0 |
| not…but constructions | 4 | 14 | 24 |

*Surface indicator only.

Prerequisite-order "violations" reported by the script are artefacts of matching the full edition's term list against tiers with different vocabularies. The Beginner tier uses "relationships" where the list expects "relation". "Carry" first appears as an ordinary verb, and "restoration" first appears as a forward pointer. The A-level preface previews T-C-R before Chapter 7 defines it. None is a concept used before it is explained.

## Human Context Load (HCL)

Load is judged against each reader's profile. High (H) means more than about four interacting novel concepts with no prior chunk to hold them.

| Passage | Beginner | Intermediate | A-level |
| --- | --- | --- | --- |
| Ch 1 Scripture and the world | L | L | M |
| Ch 2 How we know | M (machine, coherence, elasticity) | M to H (six layers, coherence scopes, elasticity, comparison) | **H** (adds accessibility respects, true and inferential logic, proof, coherence factor) |
| Ch 3 Relation before things | M (two pictures, interoperability, premise vs hypothesis) | M to H (A/B/C) | H (A/B/C with routes, grounding regress) |
| Ch 4 What can be | L | M | M to H (T0, T1, explicit and implicit constraints, opportunity) |
| Ch 5 Chance | L | M | M |
| Ch 6 Identity, materiality, time | M | M to H | H (densest physical chapter) |
| Ch 7 T-C-R | L | M | M to H (organiser and coherer, cause, enabling) |
| Ch 8 Organised identity | L (merged into Ch 7) | M | M to H |
| Ch 9 Regularity and mathematics | L (merged into Ch 5) | M | M to H |
| Ch 10 onwards (theological arc) | L to M | L to M | M |

Mitigations: the A-level Chapter 2 now opens with a roadmap of its six tools, and its tests of coherence are a list, not one 65-word sentence. A-level Chapters 3 and 6 rely on subsection headings and closing summaries. Splitting them further would break the source's chapter correspondence.

## Concept order and cohesion

- Every tier introduces each term once, at first need, and keeps it. "Constrained chance" (Beginner) and "constrained stochastic actualisation" (A-level) each name the source's single concept at the tier's register.
- The recurring stone scene gives every chapter an entry point and is closed in the last chapter of each tier.
- Bridges between chapters follow the source's question-to-question hand-offs.
- **Fixed in review:**
  - Beginner Ch 3 introduced "universal interoperability" without reusing it (wasted lifting), so the label was removed.
  - Intermediate Ch 3 cited "underdetermination", undefined at that tier, so it was replaced by the plain claim with a pointer to Ch 2.
  - Intermediate Ch 4's "non-agentic runtime" lost its explanation of "runtime" when the created-order section was cut, so a gloss was added.

## Adversarial reader passes

- **Beginner (a reader of about 12):**
  - Romans 8:20's "vanity" would be read as pride, so a one-line gloss was added.
  - The author is referred to as "the author", never by pronoun.
  - The four kinds of claim set out before Chapter 1 are reused in Chapter 12, which gives the reader a frame to hang the book's confidence on.
  - A risk remains: Chapter 3's distinction between belief from Scripture and idea being tested is the subtlest point in the book for this reader. It is stated plainly and recapped, but it is a single passage.
- **Intermediate (14 to 16):**
  - A reader may lose the A/B/C comparison in Chapter 3. Its conclusion is restated in the recap and again in Chapter 9's list of what would count against the book.
  - Chapter 6 asks the reader to hold five new ideas (equivalence class, individual, provenance, material organisation, succession). Each is in its own subsection and recapped.
- **A-level (16 to 18):**
  - A philosophy student will look for overclaiming. Each RS claim carries an explicit status, the defeaters list in Chapter 9 is complete, and the status table gives a one-page audit.
  - A physics student will press entanglement and clock rates. Both are named as unsolved, not deflected.
  - Over-long sentences in Chapters 6, 9 and 14 were split. The Chapter 14 sentence was split because it carries an integrity item (animal mortality).

## Rubric vector

| Dimension | Beginner | Intermediate | A-level | Reason and strongest weakness |
| --- | --- | --- | --- | --- |
| Fidelity to source | H | H | H | Every claim traces to revision 2.7. The weakness is that compression loses qualifications the full edition keeps; the integrity set was checked against that. |
| Status honesty | H | H | H | Hypotheses are labelled as such at every tier. At Beginner, the statuses are simplified to four kinds. |
| Concept load for reader | H | M | M | The weakness is the Intermediate Ch 2 to 3 and A-level Ch 2, 3 and 6 peaks (HCL table). |
| Cohesion and arc | H | H | H | The stone scene and question hand-offs carry the arc. At Beginner, the merged Ch 5 and Ch 7 each carry two source chapters. |
| Register fit | H | M to H | H | Intermediate sits between a list-heavy school style and continuous prose, and some sections are denser than a 14-year-old's comfort. |
| Scripture density (house style) | M | M to H | H | Beginner quotes fewer passages, by design. KJV format is preserved throughout. |
| Budget | H | M | H | Intermediate is at the 10% ceiling. |

## Red-team pass

Because most dimensions scored high, a red-team pass asked where a hostile but fair reader would object.

1. **"The short editions make the hypothesis sound more settled than the full edition does."** Checked: each tier states the hypothesis status where the idea is introduced and again in its closing chapter, and Beginner and Intermediate each list what could prove it wrong. Not upheld.
2. **"The Beginner edition still teaches a picture (matter as steady pattern) a child will take as fact."** Partly upheld. The chapter says "the book's idea" and the closing chapter lists it under "the book's best idea", but a young reader may retain the picture without the label. This is accepted as the cost of the tier and left to the author's judgment.
3. **"Animal death and the fossil record are mentioned to be dismissed."** Not upheld. Every tier states it as the author's interpretation and names the conflict as open and unresolved, as the author decided (Q11, option 1).
4. **"Intermediate overreaches its reader in Ch 2 and Ch 3."** Partly upheld. It is the main risk for this tier. The remedy, if wanted, is a touchpoint split (a short "toolkit" chapter before Ch 2), which would add length the budget does not have.

## Ranked revisions

| Rank | Item | State |
| --- | --- | --- |
| 1 | A-level Ch 2 load: roadmap and list form | Done |
| 2 | Intermediate undefined terms (underdetermination, runtime) | Done |
| 3 | Beginner wasted label (interoperability); archaic "vanity" | Done |
| 4 | Over-long A-level sentences in Ch 6, 9, 14 | Done |
| 5 | Intermediate Ch 2 and 3 peak load (red-team 4) | Open: author's call on adding a toolkit chapter |
| 6 | Beginner retention of "matter as steady pattern" without its label (red-team 2) | Open: author's call |

---

# Revision 2.9 update (19 December 2026)

Method as above: `narrative-arc` for scoping each new chapter to its tier's reader, the integrity rule for what may not be dropped, and `human-book-readability` (with `scripts/book_metrics.py`) for this review. Source: second-edition Chapters 16 and 17 (new in 2.9), the 2.9 changes to Chapters 1, 2, 6, 12, 14, 15 and 18, and Appendix E.13.

## Scope

| Tier | New chapters | Integration edits | Words, 2.8.2 → 2.9 |
| --- | --- | --- | --- |
| Beginner | 12 *Becoming Like Jesus*, 13 *Light and Darkness* (old 12 → 14) | Front; Ch 1, 2, 8, 11, 14 | 10,969 → 14,322 |
| Intermediate | 16, 17 (old 16 → 18) | Front; Ch 1, 2, 6, 12, 14, 15, 18 | 20,355 → 26,774 |
| A-level | 16, 17 (old 16 → 18; status table 17 → 19, with a 2.9 section and maturity column) | Front; Ch 1, 2, 6, 7, 12, 14, 15, 18 | 28,015 → 37,630 |

Also corrected in passing: the James 1:15 misquotation (Intermediate and A-level Ch 14), the same error fixed in the full edition in 2.9; and A-level Ch 7's pointer for the "represent" question, now Chapters 17 and 18.

## Integrity

Items I23 to I31 were added to the integrity set (tiers README). Each was checked by reading the new chapters against the list. One gap was found and fixed: Beginner Ch 12 did not say that new birth is not a change in the "deep order" (I25), so a sentence now says so and points to Ch 3. Two items are carried at Beginner in consequence only: I28's six relations are not named (the chapter keeps "one tent being a picture does not prove that everything is"), and I31's Greek gap appears as "still being checked".

## Scripture

`books/v2/tools/check_kjv_quotes.py` now recognises marked elisions ("..."): an elided quotation passes only if every piece is exact KJV text in order. Across the tiers: 140 exact, 35 partial, 10 elided, 0 mismatches. Every block quotation in the six new chapters is exact. The full edition is unchanged at 185 exact, 11 partial, 0 mismatches.

## Metric summary (indicators, not verdicts)

| Chapter | Words | Mean sentence | p90 | Long sentences | Flesch | Neighbour (Ch 11/15) mean sentence |
| --- | --- | --- | --- | --- | --- | --- |
| Beginner 12 | 1,465 | 12.9 | 22 | 0 | 78.5 | 13.4 |
| Beginner 13 | 1,358 | 12.1 | 22 | 0 | 83.9 | 13.4 |
| Intermediate 16 | 2,666 | 14.9 | 24 | 3 | 67.7 | 14.5 |
| Intermediate 17 | 2,516 | 13.4 | 24 | 1 | 72.1 | 14.5 |
| A-level 16 | 3,526 | 18.1 | 33 | 3 | 51.3 | 20.3 |
| A-level 17 | 3,527 | 15.8 | 27 | 5 | 54.4 | 20.3 |

The surface gradient between tiers is preserved, and each new chapter sits at or below its neighbour. KJV blockquotes inflate the A-level long-sentence count.

## Conceptual load (HCL)

| Passage | Tier | Novel interacting ideas | Risk | Mitigation |
| --- | --- | --- | --- | --- |
| Six principles of witness | Beginner 12; Intermediate 16 | 6 | High against the Beginner (2) and Intermediate (3) limits | One-line numbered items, each built on ideas already active (image, changed life, *transmit, carry, receive*), each with its boundary. Kept deliberately: dropping principles would drop boundaries the integrity rule protects (I26). |
| Six relations | Intermediate 17 | 6 (2 new: metaphor, typology) | Medium | Four were taught in Ch 1; only two are new. |
| Six candidates for darkness | Intermediate 17 | 6 | Medium to high | Each is a one-line verdict; the room scene from the opening anchors candidate 5. |
| Direction of language vs direction of being | All | 2 | Medium | The bedroom/room scene and "I see what you mean" precede it at every tier. |
| Romans 5 sequence | All | 4 links + ground | Medium | Modern glosses first; the single most important point (hope's ground) stated last and bolded. |

## Adversarial reader passes

- **Beginner (about 12):** would have stumbled on "predestinate" (Romans 8:29) and "pavilion" (Psalm 18:11). Both are now glossed. "Earthen vessels" and "tribulations" were already glossed. Six numbered ideas in one section are the heaviest point (above).
- **Reader who is suffering:** every tier states that suffering is not good in itself, that it does not automatically improve anyone, and that endurance never means remaining in harm, with Acts 9:23-25. The Beginner and Intermediate tiers put these in a separate list so they cannot be skimmed past.
- **Intermediate (14 to 16):** "ontological", "typology" and "manifest" are defined at first use. The risk is the density of the darkness section (above).
- **A-level:** the chapters assume B1/B3, T-C-R and the status vocabulary from earlier chapters, all of which are in place. *Theosis* is defined in the sentence that uses it.

## Red-team pass

1. **"The short editions make proposals sound adopted."** Checked: every 2.9 proposal is labelled *proposed* (Intermediate, A-level) or "new idea, still being checked" (Beginner) where it appears, and the front matter of each tier explains the label. Not upheld.
2. **"A young reader will keep 'ordinary light was made on purpose as a picture of God's light' as fact."** Partly upheld, the same kind of risk as rank 6 above. The chapter labels it twice and closes on "the author's idea, still being checked". Left to the author's judgment.
3. **"The six principles at Beginner level read as teaching on evangelism."** Partly upheld. The sixth carries Romans 10:17 and the author's open decision in plain words, but a young reader may retain "your life is the ground of witness" without "never instead of telling". Linked to the open author decision on Principle 6.
4. **"Ed is cited as an authority."** Not upheld. Every tier presents Ed as independent research whose findings constrain the book, and states what Ed has not yet studied.

## Ranked revisions (2.9)

| Rank | Item | State |
| --- | --- | --- |
| 7 | Beginner glosses for "predestinate" and "pavilion" | Done |
| 8 | Beginner I25 gap (new birth is not a change in the deep order) | Done |
| 9 | Six-item sections at Beginner and Intermediate exceed the per-section limit | Open: kept for integrity; author's call whether to trim Beginner to the three principles with the clearest boundaries |
| 10 | Beginner retention of "designed picture" and of Principle 6 without their labels (red-team 2, 3) | Open: author's call; tied to the Principle 6 decision |
| 11 | The EPUBs did not show their revision: `scripts/epub-v2.lua` dropped the whole title block, edition line included (true in 2.8.2 also, and for the full second edition) | Done: the filter now keeps the title block's tagline and edition line as a "This Edition" page after the title page, listed in the contents |
| 12 | No human read-through of the six new tier chapters | Open |

---

# Revision 2.9.1 update (19 December 2026)

**Scope.** The tiers follow the author's refinement of 2.9 (`meta/iomr-inputs/rs/author-ontological-refinement-2026-12-19.md`). Changes are in Ch 12, 13 and 14 (Beginner) and Ch 1, 2, 16, 17 and 18 (Intermediate and A-level), the A-level status table, and every front matter. No chapters are added or renumbered.

**Integrity.** I26 and I29 recorded 2.9 readings the author has superseded: a dissonance with Romans 10:17, and rest at substrate depth set aside because of physics. Both are revised, and I32 to I35 added. The changed chapters were checked against each item. One fault was found and fixed in the Beginner draft: the author's idea of darkness was introduced with a gendered pronoun ("his own", "He means"). The author's pronouns are not stated, so the text now names none.

**A defect from 2.9, fixed.** The 2.9 edit of the tiers README dropped its Build and Outcome sections. They are restored and updated.

**Scripture.** All three tiers: 0 mismatches (`check_kjv_quotes.py`). New full quotations: Matthew 5:14–16, 2 Timothy 2:3, 2 Corinthians 12:2–4, Exodus 33:20–23 (33:22 at Beginner); 1 Samuel 17:37 in full at A-level, quoted in prose at the others.

**Load.** The heaviest new passages are the seven concepts of darkness and the seven processes of witness, both lists of seven at Intermediate. As in 2.9 (rank 9), they are kept for integrity as one-line items. At Beginner the seven concepts are *not* listed. The tier carries only the consequences its reader needs: darkness is what we can't reach or see; it may be the sign of something hidden; and God's darkness may be his glory held back.

| Rank | Item | State |
| --- | --- | --- |
| 13 | Gendered pronoun for the author in the Beginner draft | Done |
| 14 | Intermediate lists of seven (darkness; witness) exceed the per-section limit | Open: kept for integrity, as rank 9 |
| 15 | Tiers README Build and Outcome sections lost in 2.9 | Done (restored) |
| 16 | No human read-through of the 2.9.1 tier changes | Open |

