# Amendment to the Narrative Arc skill: shared descriptors across a long document

**Applies to:** the `narrative-arc` skill. **Applied on 21 December 2026** to the installed copy (`~/.claude/skills/narrative-arc/SKILL.md`), to the SCL repository's `.kiro/skills/narrative-arc/SKILL.md`, and to this repository's `.claude/skills/narrative-arc/SKILL.md`, which now hold the amended text. This file remains the record of what changed and why.

**Status:** proposal from the CBO shared-descriptors rewrite (brief in this PR). Evidence: `books/v2/analysis/shared-descriptors-editorial-pilot.md` on the manuscript branch, §2.5 and §6.

**Division of labour:** Narrative Arc owns the map: what the reader needs, where it is taught, and what each later use needs from it. Before the Message owns the wording at each use (see the companion amendment).

## Where it goes

1. Insert the new section below as **§4a**, after "4. Build the arc" and before "5. Write with the per-phrase method".
2. Replace the second paragraph of §5 ("Introduce each new concept **once**…") with the replacement text given at the end.
3. Add the two guardrails at the end of "Guardrails".
4. In "Output format", add to the coverage note: "for a long document, the shared-descriptor map (§4a), or a link to it".

## New section §4a

```markdown
## 4a. Map shared descriptors across the whole document

In a long document the same piece of information does work in many places. A
**descriptor** is any claim, distinction, inferential step or example that more
than one unit depends on. Map descriptors at the smallest level that changes an
editorial decision, and give each **one identity**, linked to every unit
(CUV) that uses it. Two units that use "the same idea" may need different
parts of it; record which part.

At each use, record four things, and judge them independently:

| Record | Question | Scale |
| --- | --- | --- |
| **Familiar before the document** | What is this reader likely to know already, and why? Recognising a term is not knowing the distinction the inference needs. | likely / mixed / unlikely, with a reason |
| **Earlier encounters** | Where, in reading order, was it taught, cued or applied? What did each encounter actually do? How much has come between? | list, with function and distance |
| **Importance to the document** | How many later inferences depend on it? | pivotal / supporting / local |
| **Criticality here** | Does the inference at this point fail without it? | essential / helpful / incidental |

Then choose a treatment and hand it to the per-phrase writing (Before the
Message): **assume** (the reader has it), **cue** (retrieve it with a phrase,
image, term or reference), **teach** (first full explanation), **reinforce**
(a purposeful return that strengthens it) or **develop** (new work for it to do).

Use distance as evidence for a reminder, not as a rule. Use importance to pick
the few pivotal ideas that deserve repeated, varied encounters. Use
criticality to decide whether a reminder belongs in the main line of the
argument or can be optional.

### Diagnose before rewriting

Look for these patterns; each has been the cause of real reader effort:

1. **Re-explanation.** A descriptor shared by several units is explained in
   full at more than one of them.
2. **Payoff before need.** A distinction is explained before the reader can
   use it, or before its own prerequisites have been taught. Check every first
   teaching against what it depends on.
3. **Revision notes in the reading path.** In a living document, refinements
   tend to be written at the first place a topic appears, with a note of when
   they were made. That puts the history in the reader's way. Move each
   refinement to the use it modifies; leave the history to the change record,
   and the date or maturity to the passage's status line. Keep a history in
   the text only where showing the change is itself the point.
4. **Recap instead of reactivation.** A section that summarises earlier
   sections is not the same as one that brings back what *its own*
   inferences need. Derive a recap from the inferences that follow it, in the
   order they use them. This often exposes a dependency the old recap missed.
5. **Equal emphasis.** Supporting material is given the same weight as the
   main advance, so the reader cannot see what is new.
6. **Misdirected routes.** Forward pointers, cross-references and index or
   glossary entries are routes too. Check that each names the place where the
   work is actually done, and update them whenever a teaching moves.

### Plan routes back

When a later step depends on something taught long before, decide in the map:

- If the earlier distinction is **essential** to the current inference, the
  main text carries the cue or the necessary part of the explanation, so the
  argument can be followed on a continuous read.
- If a fuller reminder would **help** after a long gap, plan a footnote or
  note with the exact earlier location (chapter and section, linked where the
  format allows) and enough of the distinction to orient the reader.
- If a pointer is all that helps, a precise cross-reference is enough.

### Follow every dependency of a move

When a first teaching moves, or an explanation is shortened, check every
later use of that descriptor, and read each revised stretch together with its
neighbours on either side. Where the document has traceability checks that
pin wording to a location, list those phrases before moving text, so a
reordering does not silently break them.

### Record the map

One row per consequential occurrence, reusing the descriptor's identity:

| Descriptor ID and exact idea | Unit and passage anchor | Familiar before the document, and why | Earlier encounters and likely recall | Importance | Criticality here | What the passage adds | Treatment and rationale |
```

## Replacement for the second paragraph of §5

```markdown
Name each concept with one term and reuse it; never let two words name one
thing. Teach each concept **fully once**, at the first unit that needs it and
after its prerequisites. Later uses are cued, reinforced or developed as the
§4a map decides, not re-taught by default. A pivotal concept may deserve
several encounters; give each one a purpose.
```

## Guardrails to add

```markdown
- A reminder must not restate a claim more strongly than where it was taught:
  recall the claim with its bound and its status.
- Moving or shortening an explanation is complete only when every later use
  of it has been checked.
```

## Why each addition is proposed

| Addition | Evidence from the CBO rewrite |
| --- | --- |
| One identity per descriptor; four independent judgements | The light, darkness and manifestation thread recurs in at least eleven chapters. Its descriptors needed different treatment at each use: taught in Ch 1, cued in Ch 14, developed in Ch 17 (report §2.2) |
| Diagnostic 3 (revision notes) | Ch 1 carried a 2.9 revision note that placed the first light within "the first creative act" two sections before the creative acts were taught (report §2.1, item 1) |
| Diagnostic 4 (recap vs reactivation) | Ch 17's recap omitted Ch 7, on which its last third depends; deriving the recap from the chapter's inferences found it (report §2.1, item 3) |
| Routes back | Ch 17's concept 7 depends on Ch 7, nine chapters earlier; the main prose now carries the two steps and a linked footnote restates them (report §2.3) |
| Diagnostic 6 (misdirected routes) | Ch 7 named Ch 18 for a question that Ch 17 takes up; the glossary's *Manifestation* entry did not cite the chapters that now teach it (report §6) |
| Diagnostic 3, status line | Chs 6, 14 and 18 opened passages with revision dates ("The author refined this account in December 2026…"); the dates already stood in their status lines (report §3) |
| Pinned phrases | The CBO register pins 105 phrases (70 for record meaning, 35 for relationships) to chapter files; the map listed them before Ch 1 was restructured, and none broke |
