---
name: scene-extraction
description: Identify and map individual scenes within a chapter, extracting structure, goals, conflicts, and beats from existing prose. Inverse of scene-outlining. Use when the user wants to extract scenes, map scene structure, identify scene breaks, or mentions scene extraction or scene mapping.
---

# Scene Extraction

## Purpose

Reverse-engineer a chapter's scene structure from its prose. Identify where scenes begin and end, what each scene accomplishes, and how they connect. This produces a scene map in the same format as the scene-outlining skill's output -- making extracted structure directly comparable to authored outlines.

## Workflow

1. **Read the chapter** from `analysis/<book-title>/raw-chapters/chNN-*.md`
2. **Read the chapter analysis** from `analysis/<book-title>/extracted/chapters/chNN/analysis.md` (if it exists)
3. **Identify scene boundaries** -- Find every scene break (explicit or implicit)
4. **Analyze each scene** following the structure below
5. **Write to file** at `analysis/<book-title>/extracted/chapters/chNN/scene-map.md`
6. **Review with user**

## Scene Boundary Detection

Scenes break at:

- **Explicit markers**: Section breaks (blank lines, symbols like `***` or `---`, extra whitespace)
- **Time jumps**: A shift forward or backward in time
- **Location changes**: The action moves to a new physical space
- **POV shifts**: The focal character changes
- **Tonal ruptures**: A sharp change in mood or pace that signals a new unit

When boundaries are ambiguous, note the ambiguity and explain your reasoning.

## Scene Map Structure

```markdown
# Chapter [N] Scene Map: [CHAPTER TITLE]

## Chapter Purpose (Inferred)

- **Plot function**: What plot beat does this chapter deliver?
- **Character function**: What character development occurs?
- **Reader experience**: What is the reader meant to feel by chapter's end?

## Entering State

- **Physical location**: Where are we?
- **Temporal position**: When is this, relative to the previous chapter?
- **POV character's emotional state**: How are they feeling coming in?
- **Information asymmetry**: What does the reader know that the character does not, or vice versa?

---

## Scene 1: [INFERRED SCENE TITLE]

- **Line range**: [approximate start-end lines in the chapter file]
- **POV**: [character name]
- **Location**: [specific place]
- **Time**: [when, relative to previous scene]
- **Goal**: What does the POV character want in this scene?
- **Obstacle**: What prevents them?
- **Outcome**: (success / failure / complication / twist)
- **Emotional Beat**: What does the character feel at scene's end?
- **Information Revealed**: What does the reader learn?
- **Sensory Focus**: Which senses dominate?
- **Key Dialogue Moment**: The most important exchange (quoted or summarized)
- **Transition Method**: How does the author move to the next scene?
- **Scene Justification**: Which criteria does this scene meet?
  - [ ] Advances plot
  - [ ] Reveals character
  - [ ] Raises stakes
  - [ ] Delivers on a promise
  - [ ] Plants a seed

## Scene 2: [INFERRED SCENE TITLE]

(same structure)

---

## Exiting State

- **Physical location**: Where are we?
- **What changed**: What is different from the chapter's opening?
- **POV character's emotional state**: How are they feeling leaving?
- **Forward pull**: What question is the reader asking?

## Continuity Artifacts

- **Promises planted**: Setups that need future payoff
- **Character knowledge changes**: What characters now know (or think they know)
- **Physical state changes**: Injuries, objects gained/lost, location shifts
- **Relationship shifts**: Any relationships that moved
```

## Scene Justification Audit

After extracting all scenes, verify each passes at least TWO of the five justification criteria. If a scene only passes one, note it as a **structural weakness** -- the author may be using it for pacing or atmosphere, but it is worth flagging.

## Guidelines

- **Respect ambiguity**: Some literary fiction deliberately blurs scene boundaries. Note when you are making a judgment call.
- **Quote evidence**: For goals, obstacles, and emotional beats, cite the text that supports your reading.
- **Track the unsaid**: What information is the author deliberately withholding? Scene extraction should surface the negative space.
- **Consecutive consistency**: Scene maps should be consistent in granularity across chapters. If Chapter 3 has 5 scenes, Chapter 4 should not suddenly have 15 unless the prose genuinely warrants it.

## Validation Checklist

- [ ] Every scene boundary is justified (explicit marker or implicit shift)
- [ ] Each scene has a clear goal/obstacle/outcome structure identified
- [ ] Entering and exiting states are defined
- [ ] Scene justification criteria are checked for each scene
- [ ] Continuity artifacts are noted
- [ ] Scene map is saved to `analysis/<book-title>/extracted/chapters/chNN/scene-map.md`
