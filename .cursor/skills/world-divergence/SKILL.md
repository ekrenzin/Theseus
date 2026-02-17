---
name: world-divergence
description: Transform an extracted world bible into an original parallel world that shares structural DNA but is fully reimagined in specifics. Use when the user wants to diverge a world, create a parallel setting, transmute world-building, or mentions world divergence, setting transmutation, or parallel world creation.
---

# World Divergence

## Purpose

Take an extracted world bible and the derivative blueprint, then generate an original world that shares the source's structural wisdom but is unrecognizable as derivative. The result is a complete world bible in the same format as the world-building skill's output, ready to feed character design and plot outlining.

## Workflow

1. **Read the derivative blueprint** from `books/<book-title>/derivative-blueprint.md`
2. **Read the source world bible(s)** from `analysis/<source>/extracted/world-bible.md`
3. **Extract structural principles** -- Identify WHY the source world works, not WHAT it contains
4. **Generate the diverged world** following the method below
5. **Run the recognition test**
6. **Write to file** at `books/<book-title>/world/world-bible.md`
7. **Review with user**

## The Divergence Method

For each section of the source world bible, follow this three-step process:

### Step 1: Extract the Principle

Ask: "What structural purpose does this element serve in the story?"

```markdown
Source: Magic requires years of academic study at institutions
Principle: Power is gated by education, creating class tension between trained and untrained
```

### Step 2: Find a Parallel Track

Ask: "What other system could serve the same structural purpose?"

```markdown
Parallel options for "power gated by education":
- Power gated by biological inheritance (different: now it's nature vs nurture)
- Power gated by geographic access (different: now it's about place, not knowledge)
- Power gated by sacrifice/cost (different: now it's about willingness, not ability)
- Power gated by age/experience (different: now it's generational)
```

### Step 3: Develop the Parallel

Build out the chosen parallel with enough specificity that it feels like its own creation, not a reskin.

## Section-by-Section Divergence Guide

### Core Concept
- **Keep**: Genre, general tone family (per blueprint)
- **Change**: The specific hook, the elevator pitch, the central conceit
- **Method**: Start with the thematic core from the blueprint. What world would naturally produce that theme?

### Geography
- **Keep**: Nothing. Geography is the most recognizable element.
- **Change**: Everything -- scale, climate, landforms, spatial relationships
- **Method**: Start from the story's needs. What geography creates the right conflicts and constraints?

### History
- **Keep**: The pattern of conflict escalation that creates present-day tension
- **Change**: All specific events, figures, dates, cultures involved
- **Method**: Work backward from present-day conflicts. What history would produce them?

### Cultures and Societies
- **Keep**: The structural relationships between groups (tension patterns, power dynamics)
- **Change**: All specific cultures, customs, values, aesthetics
- **Method**: Design cultures that naturally produce the tension patterns you need

### Power Structures
- **Keep**: The type of power imbalance that drives conflict
- **Change**: The specific institutions, hierarchies, titles, mechanisms
- **Method**: What institutions would naturally arise from your new cultures and history?

### Rules of the World
- **Keep**: The narrative function of the rules (how they create constraints and costs)
- **Change**: The specific mechanics, terminology, limitations
- **Method**: Build rules that serve your thematic core. Every rule should create story-relevant tension.

### Daily Life
- **Keep**: The level of groundedness (how much mundane detail exists)
- **Change**: All specific details
- **Method**: Derive daily life from your world's rules, cultures, and geography

### Conflict Landscape
- **Keep**: The number and layering of conflict sources
- **Change**: The specific conflicts, factions, stakes
- **Method**: Conflicts should emerge naturally from everything above

### Sensory Palette
- **Keep**: The sensory density level (how much sensory detail the story uses)
- **Change**: The specific sensory signatures
- **Method**: Every location and culture should have a unique sensory fingerprint

## The Recognition Test

After generating the diverged world, apply these checks:

1. **Name Test**: Do any proper nouns (places, cultures, titles, terms) resemble the source? If yes, rename.
2. **Elevator Pitch Test**: Could someone describe this world and accidentally describe the source? If yes, diverge the concept further.
3. **Map Test**: If you drew both worlds' maps, would they look related? If yes, redesign geography.
4. **Magic/System Test**: If you described both power systems to someone, would they notice the similarity? If yes, add at least 2 more transformations.
5. **Culture Test**: Do any cultures feel like renamed versions of source cultures? If yes, redesign from their values outward.
6. **Reader Test**: If a fan of the source read your world bible, would they say "this is just X with the names changed"? If yes, you haven't diverged enough.

## Guidelines

- **Understand before you transform**: You must know WHY an element works in the source before you can create something that serves the same function differently.
- **Divergence is not inversion**: "The opposite of the source" is still defined by the source. True divergence finds a parallel track, not the mirror image.
- **Internal consistency over source fidelity**: If your new world's internal logic demands something that doesn't match the source's pattern, follow your world's logic. The source is fuel, not a blueprint.
- **Name everything fresh**: Use different linguistic roots, different naming conventions, different cultural aesthetics for your terminology.
- **Build in your own gaps**: A good world has deliberate unknowns. Don't feel compelled to fill every gap the source left open.

## Validation Checklist

- [ ] Derivative blueprint was read and followed
- [ ] Every section of the source world bible has a documented structural principle
- [ ] Every structural principle has been developed down a parallel track
- [ ] The Recognition Test passes on all 6 checks
- [ ] No proper nouns overlap with any source material
- [ ] World bible follows the world-building skill's format
- [ ] Internal consistency is maintained (rules, history, and cultures align)
- [ ] World bible is written to `books/<book-title>/world/world-bible.md`
