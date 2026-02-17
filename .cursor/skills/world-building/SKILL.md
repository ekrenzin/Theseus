---
name: world-building
description: Build detailed fictional worlds from scratch including geography, history, cultures, magic systems, politics, and rules. Use when the user wants to create a new world, setting, or universe for a story, or mentions world building, setting design, or world bible.
---

# World Building

## Purpose

Generate a comprehensive world bible that serves as the foundation for all characters, plots, and scenes in a book.

## Workflow

1. **Gather the seed** -- Ask the user for their core concept, genre, and any constraints
2. **Generate the world bible** following the structure below
3. **Write to file** at `books/<book-title>/world/world-bible.md`
4. **Review with user** -- Present a summary and ask for revisions

## World Bible Structure

Generate a document with these sections:

```markdown
# World Bible: [WORLD NAME]

## Core Concept

One-paragraph elevator pitch for this world.

## Genre and Tone

Genre, subgenre, comparable works, intended tone.

## Geography

- Continents/regions/cities
- Climate and terrain
- Key locations relevant to the story
- Maps (described textually)

## History

- Creation or origin (if relevant)
- Major historical events (timeline)
- Recent history leading to story's present

## Cultures and Societies

For each major culture:

- Name and territory
- Values and taboos
- Social structure / class system
- Customs and rituals
- Relationship to other cultures

## Power Structures

- Governments / ruling bodies
- Military or enforcement
- Economic systems
- Underground / criminal elements

## Rules of the World

- Physics (if different from reality)
- Magic system / technology level / supernatural rules
- What is possible and what is impossible
- Costs and limitations of power

## Daily Life

- What does an ordinary day look like?
- Common occupations
- Food, clothing, transportation
- Communication methods

## Conflict Landscape

- Active wars or tensions
- Ideological divides
- Resource scarcity
- Fault lines that the story can exploit

## Sensory Palette

- What does this world sound like?
- What does it smell like?
- Key visual motifs
- Textures and physical sensations
```

## Guidelines

- Every rule must have a cost or limitation. Unlimited power breaks stories.
- Ground the fantastic in the mundane. Include daily-life details.
- Build in conflict. Every culture, system, or rule should create tension somewhere.
- Leave deliberate gaps. Not everything needs to be defined upfront -- leave room for discovery during writing.
- Focus depth on what the story needs. If the story takes place in one city, that city needs more detail than distant continents.

## Validation Checklist

After generating the world bible, verify:

- [ ] The world has internal consistency (rules do not contradict each other)
- [ ] There are at least 3 sources of built-in conflict
- [ ] Daily life is described concretely enough to write scenes in
- [ ] The sensory palette is specific (not generic fantasy/sci-fi)
- [ ] Power systems have clear costs and limits
