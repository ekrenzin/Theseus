---
name: scene-outlining
description: Break a chapter into individual scenes with POV, goals, conflicts, outcomes, and emotional beats. Use when the user wants to outline scenes, break down a chapter, plan scene beats, or mentions scene outline or scene breakdown.
---

# Scene Outlining

## Purpose

Create a detailed scene-by-scene outline for a chapter before any prose is written. Every scene must justify its existence by advancing plot, revealing character, or both.

## Workflow

1. **Read existing materials** -- Read the plot outline, relevant character sheets, style guide, and any previous chapter outlines
2. **Identify the chapter's job** -- From the plot outline, what must this chapter accomplish?
3. **Break into scenes** following the structure below
4. **Verify continuity** -- Check against previous chapters for consistency
5. **Write to file** at `books/<book-title>/chapters/chNN/outline.md`
6. **Review with user**

## Scene Outline Structure

```markdown
# Chapter [N] Scene Outline: [WORKING TITLE]

## Chapter Purpose

- **Plot function**: What plot beat does this chapter deliver?
- **Character function**: What character development happens?
- **Reader experience**: What should the reader feel at the end of this chapter?

## Entering State

- Where are we physically?
- What just happened in the previous chapter?
- What is the POV character's emotional state entering?
- What does the reader know vs. what does the character know?

---

## Scene 1: [SCENE TITLE]

- **POV**: [character name]
- **Location**: [specific place]
- **Time**: [when, relative to previous scene]
- **Goal**: What does the POV character want in this scene?
- **Obstacle**: What prevents them from getting it?
- **Outcome**: (success / failure / complication / twist)
- **Emotional Beat**: What does the character feel at the end?
- **Information Revealed**: What does the reader learn?
- **Sensory Focus**: Which senses to emphasize?
- **Key Dialogue Moment**: The most important exchange (summarized)
- **Transition to Next Scene**: How do we move forward?

## Scene 2: [SCENE TITLE]

(same structure)

---

## Exiting State

- Where are we physically?
- What has changed since the chapter began?
- POV character's emotional state leaving?
- What question is the reader asking? (chapter hook)

## Continuity Notes

- Items/details that must be tracked going forward
- Promises planted in this chapter
- Character knowledge changes
```

## Scene Justification Test

Every scene must pass at least TWO of these:

1. **Advances the plot** -- Something happens that changes what is possible
2. **Reveals character** -- We learn something new about who someone is
3. **Raises stakes** -- The consequences of failure increase
4. **Delivers on a promise** -- A setup from earlier pays off
5. **Plants a seed** -- Something is established for future payoff

If a scene only passes one test, it should be merged with another scene or cut.

## Pacing Within a Chapter

- Open with momentum. The first scene should hook the reader within its first paragraph.
- Vary scene length. Not every scene should be the same weight.
- End on a question. The last scene should create forward pull into the next chapter.
- Alternate tension levels between scenes within a chapter.

## Continuity Protocol

Before outlining, verify:

- What injuries or conditions carry over?
- What time of day is it?
- What does the character know at this point (and not know)?
- What relationships are strained or strengthened?
- What objects or MacGuffins are in play?

## Validation Checklist

- [ ] Every scene passes the Scene Justification Test (2+ criteria)
- [ ] Entering and exiting states are explicitly defined
- [ ] Continuity with previous chapters is verified
- [ ] Each scene has a clear goal/obstacle/outcome structure
- [ ] Emotional beats create a meaningful arc within the chapter
- [ ] The chapter ends with forward pull
- [ ] Outline is saved to `books/<book-title>/chapters/chNN/outline.md`
