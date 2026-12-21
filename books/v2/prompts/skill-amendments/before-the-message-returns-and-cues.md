# Amendment to the Before the Message skill: returning to what the reader has met before

**Applies to:** the `before-the-message` skill. **Applied on 21 December 2026** to the installed copy (`~/.claude/skills/before-the-message/SKILL.md`), to the SCL repository's `.kiro/skills/before-the-message/SKILL.md`, and to this repository's `.claude/skills/before-the-message/SKILL.md`, which now hold the amended text. This file remains the record of what changed and why.

**Status:** proposal from the CBO shared-descriptors rewrite (brief in this PR). Evidence: `books/v2/analysis/shared-descriptors-editorial-pilot.md` on the manuscript branch, §2.5 and §6.

**Division of labour:** Narrative Arc decides, in its shared-descriptor map, what each passage needs from an earlier idea and which treatment it gets. Before the Message turns that decision into words. In a single message the same steps apply, with the recipient's earlier conversations standing in for earlier chapters.

## Where it goes

1. Insert the new subsection below as **Step 4a**, after "4. Recipient model check — no wasted lifting".
2. Add "Returns" to the checklist, after "Dependencies".
3. Add the guardrail at the end of "Guardrails".

## New Step 4a

```markdown
### 4a. Returning to something the recipient has met before

When a message or passage depends on something the recipient has already
encountered, decide how much of it to bring back. Choose one treatment:

| Treatment | Use when | What it looks like |
| --- | --- | --- |
| **Assume** | They certainly have it and the step does not turn on its detail | No words |
| **Cue** | They have met it, and a reminder of the right detail is enough | A phrase, a familiar image, the term they learnt, or an exact reference |
| **Teach** | They have not met it in the form this step needs | A full explanation, at the first point it is needed and after its prerequisites |
| **Reinforce** | It is pivotal and this is a deliberate return | A fresh example, implication, application or question, with a purpose you can state |
| **Develop** | The step makes it do new work | Name it, then put the new work in the foreground |

Rules for the wording:

1. **Put the new thought in the foreground.** The reminder serves the new
   step. Keep it to a clause or a sentence unless the inference needs the
   whole earlier argument.
2. **Retrieve the exact detail.** Use the term, image or scene the reader
   learnt it by. Recognising a word is not recalling the distinction; cue
   the distinction itself. When teaching, name the distinction where the
   example that teaches it is given, so later cues can use the example.
3. **Vary the encounter with pivotal ideas.** Return through a new example,
   implication or application, or a familiar scene seen from another side,
   rather than repeating the first explanation. Each return should do
   something the earlier ones did not.
4. **Keep essential reminders in the main text.** If the current inference
   fails without the earlier distinction, the cue belongs in the line of the
   argument, so the reader can follow it without leaving the page.
5. **Offer optional reminders as a route back.** After a long gap, a fuller
   reminder can go in a short note with the exact earlier location (chapter
   and section, linked where the format allows) and enough of the
   distinction to orient the reader. Place it so a reader who remembers can
   keep going and one who does not can find the explanation without
   searching.
6. **Recall the bound with the claim.** A reminder carries the same
   qualification and status as the original. A shortened reminder that
   drops "the author's interpretation" or "not a thing" has changed the claim.
```

## Guardrail to add

```markdown
- Never shorten a reminder by dropping a qualification, status or
  uncertainty that the original carried.
```

## Why each addition is proposed

| Addition | Evidence from the CBO rewrite |
| --- | --- |
| Five treatments | The map in the report uses all five; each row records which one and why (report §2.2) |
| New thought in the foreground | Ch 17's section on the first light re-taught the three creative acts before reaching its question. It now recalls them in a sentence, and the section develops the answer (report §2.3) |
| Retrieve the exact detail; vary the encounter | The preface promises the stone scene as a common reference point. Used in Ch 1 to show light making a thing manifest, and in Ch 17 seen "from the other side" in a dark room, it cues the distinction while giving a fresh encounter (report §2.3) |
| Name the distinction at its example | Ch 2 taught observational versus ontological equivalence with two drums that sound the same notes, but named it 230 lines later. Named at the drums, it could be cued in one sentence in Chs 7 and 17 (report §4) |
| Routes back | Ch 17's footnote to Ch 7 restates the two steps of the earlier argument and links to both sections (report §2.3) |
| Recall the bound with the claim | Ch 1 stated "a real condition" two paragraphs before its bound ("real, nameable and bounded, not a thing"); they now stand together, and Ch 17's recap repeats the bound with the claim (report §2.3) |
