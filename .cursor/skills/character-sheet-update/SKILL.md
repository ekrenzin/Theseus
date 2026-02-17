---
name: character-sheet-update
description: Update all character sheets after a chapter or scene is written to reflect emotional shifts, new knowledge, relationship changes, and continuity details. Use after writing any chapter, when the user says update characters, sync sheets, or refresh character sheets.
---

# Character Sheet Update

## Purpose

After every chapter is written, update every affected character's sheet so that the cast remains a living, evolving group of people. This is the feedback loop that keeps characters realistic across the entire book.

## Why This Matters

Without this step:

- Characters forget what happened to them
- Relationships reset between chapters
- Emotional arcs flatten
- Continuity errors multiply
- Characters become interchangeable

## Workflow

1. **Read the chapter just written** at `books/<book-title>/chapters/chNN/chapter.md`
2. **Identify all characters** who appeared in or were affected by the chapter (including off-screen effects)
3. **For each character**, update their sheet following the update protocol below
4. **Cross-reference relationships** -- if Character A's view of Character B changed, update both sheets
5. **Write updates** to each character file at `books/<book-title>/characters/<character-name>.md`
6. **Log the update** in the character's Chapter Log table

## Update Protocol

For each character affected by the chapter, review and update these sections:

### Arc Tracking: Chapter Log

Add a new row to the Chapter Log table:

| Chapter | Key Event                       | Emotional Shift                   | Relationship Change           | New Knowledge                   |
| ------- | ------------------------------- | --------------------------------- | ----------------------------- | ------------------------------- |
| [N]     | What happened to or around them | How their emotional state changed | Any relationship that shifted | What they learned or discovered |

### Arc Tracking: Current State

Update the "Current State" section to reflect their post-chapter condition:

- **Emotional State**: How are they feeling right now?
- **Worldview**: Has their perspective shifted?
- **Key Beliefs**: Have any beliefs been challenged or reinforced?
- **Open Wounds/Unresolved Tensions**: What is eating at them?

### Relationships Table

If any relationship changed:

- Update the Dynamic and Tension columns
- Be specific about what changed and why

### Speech and Mannerisms

If the chapter revealed new speech patterns or the character has started speaking differently due to events:

- Update speech notes accordingly

### Background: Secrets

If a secret was revealed or a new secret was created:

- Update the Secrets field

## Cascade Check

After updating all directly affected characters, ask:

1. **Would any off-screen character be affected by what happened?** (e.g., news travels, someone discovers something)
2. **Do any relationship changes create ripple effects?** (e.g., if A betrayed B, does C who is loyal to B now distrust A?)
3. **Are there faction or group-level changes?** (e.g., a character's actions affect their entire organization)

If yes to any, update those characters too.

## Consistency Audit

After all updates, verify:

- [ ] Every character who appeared in the chapter has an updated Chapter Log entry
- [ ] Current State sections reflect the end of the chapter, not the beginning
- [ ] Relationship changes are reflected on BOTH sides of the relationship
- [ ] No character knows something they should not know
- [ ] No character has forgotten something they should remember
- [ ] Emotional states are logically consistent with what happened
- [ ] Secrets are tracked accurately

## Red Flags to Watch For

- A character's emotional state is the same as it was 3 chapters ago (stagnation)
- Two characters have identical Current State descriptions (homogenization)
- A relationship has not changed despite major plot events (missed opportunity)
- A character has no open wounds or tensions (too resolved, unrealistic)

## Output

For each updated character, the skill modifies the existing character sheet file in place. Do not create new files -- update the existing ones.

After updates are complete, provide a brief summary:

```
Character Update Summary - Chapter [N]
- [Character A]: [one-line summary of what changed]
- [Character B]: [one-line summary of what changed]
- Cascade updates: [any ripple effects noted]
- Continuity flags: [any issues found]
```
