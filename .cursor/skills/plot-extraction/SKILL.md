---
name: plot-extraction
description: Reverse-engineer the complete plot structure from an existing book, mapping act structure, character arcs, subplots, and narrative promises. Inverse of plot-outlining. Use when the user wants to extract plot structure, map a story's arc, analyze narrative structure, or mentions plot extraction or story structure analysis.
---

# Plot Extraction

## Purpose

Reconstruct the full plot architecture from a completed book. Produce a plot outline in the same format as the plot-outlining skill's output -- mapping act structure, character arcs, subplots, and the promises/payoffs system. The result should be detailed enough that someone could use it as a blueprint.

## Workflow

1. **Read all scene maps** from `analysis/<book-title>/extracted/chapters/*/scene-map.md`
2. **Read chapter analyses** from `analysis/<book-title>/extracted/chapters/*/analysis.md`
3. **Read character sheets** from `analysis/<book-title>/extracted/characters/`
4. **Map the plot structure** following the framework below
5. **Write to file** at `analysis/<book-title>/extracted/plot-outline.md`
6. **Review with user**

## Plot Outline Structure

```markdown
# Extracted Plot Outline: [BOOK TITLE]

## Premise

One sentence: [CHARACTER] must [ACTION] or else [STAKES].

## Central Conflict

- **External conflict**: What is physically happening?
- **Internal conflict**: What is psychologically at stake?
- **Thematic conflict**: What idea or question is the book testing?
- **Evidence**: [key scenes that establish each conflict layer]

## Act Structure

### Act 1: Setup (Chapters [N]-[N])

- **Opening Image**: What does the world look like before the story changes it?
  - [cite the opening scene]
- **Status Quo**: The protagonist's ordinary world and its hidden problems
  - [describe with evidence]
- **Inciting Incident**: The event that makes the old life impossible
  - [chapter, scene, and what happens]
- **Debate/Refusal**: Why the protagonist resists the call
  - [evidence of hesitation or resistance]
- **Threshold**: The moment of commitment
  - [the specific scene where they commit]

### Act 2A: Complication (Chapters [N]-[N])

- **New World**: What unfamiliar territory does the protagonist enter?
- **Fun and Games**: Where the premise delivers on its promise
- **Allies and Enemies**: Key relationships that form or reveal themselves
- **Midpoint**: The major revelation or reversal
  - Type: (false victory / false defeat / revelation)
  - [specific scene and its impact]

### Act 2B: Escalation (Chapters [N]-[N])

- **Consequences**: How the midpoint fallout changes everything
- **Tightening Noose**: How antagonist pressure increases
- **All Is Lost**: The protagonist's lowest point
  - [specific scene]
- **Dark Night of the Soul**: The emotional reckoning
  - [how the internal conflict surfaces]

### Act 3: Resolution (Chapters [N]-[N])

- **Synthesis**: What the protagonist integrates from their journey
- **Climax**: How external and internal conflicts collide
  - [the climactic scene(s)]
- **Resolution**: The new equilibrium
- **Closing Image**: Mirror of the opening image
  - [cite the closing scene and compare to the opening]

## Chapter-by-Chapter Beat Map

| Ch  | Title | Key Event | POV | Plot Beat | Tension Level |
| --- | ----- | --------- | --- | --------- | ------------- |
| 1   |       |           |     |           |               |
| 2   |       |           |     |           |               |
| ... |       |           |     |           |               |

## Character Arc Map

For each major character:
| Character | Want | Need | Arc Start | Midpoint Shift | Arc End | Transformation |
|-----------|------|------|-----------|----------------|---------|----------------|
| | | | | | | |

## Subplot Threads

| Subplot | Characters | Introduced | Connects to Main Plot At | Resolution | Chapter Resolved |
| ------- | ---------- | ---------- | ------------------------ | ---------- | ---------------- |
|         |            |            |                          |            |                  |

## Promises and Payoffs

| Promise (setup) | Chapter Planted | Payoff | Chapter Delivered | Gap (chapters) |
| --------------- | --------------- | ------ | ----------------- | -------------- |
|                 |                 |        |                   |                |

## Unfired Chekhov's Guns

Setups that were never paid off (if any):
| Setup | Chapter Planted | Expected Payoff | Status |
|-------|-----------------|-----------------|--------|
| | | | (dropped / sequel-bait / oversight) |

## Tension Escalation Map

For each chapter, rate tension 1-10 and note the trajectory:
| Chapter | Tension (1-10) | Direction | Notes |
|---------|---------------|-----------|-------|
| | | (rising / falling / plateau) | |

## Structural Observations

- **Pacing rhythm**: How does the author alternate tension and relief?
- **Information distribution**: When does the reader learn key facts vs. the characters?
- **Structural symmetry**: Any mirrored scenes, parallel arcs, or bookend structures?
- **Departures from convention**: Where does the structure break expected patterns?
```

## Guidelines

- **Map what exists, not what "should" exist**: If the book doesn't have a clean three-act structure, say so. Not every book follows the template.
- **Note structural innovations**: If the author does something unusual with structure, flag it as a technique worth studying.
- **Track promises rigorously**: Every setup must be accounted for -- either paid off, dropped, or sequel-baited.
- **Distinguish plot from story**: Plot is what happens. Story is what it means. Map both.

## Validation Checklist

- [ ] Premise can be stated in one sentence
- [ ] All three conflict layers are identified with evidence
- [ ] Act turning points are pinpointed to specific chapters and scenes
- [ ] Character arc map covers all major characters
- [ ] Every subplot is traced from introduction to resolution
- [ ] Promises and payoffs are tracked with chapter numbers
- [ ] Unfired Chekhov's guns are noted (if any)
- [ ] Tension escalation map covers every chapter
- [ ] Plot outline is saved to `analysis/<book-title>/extracted/plot-outline.md`
