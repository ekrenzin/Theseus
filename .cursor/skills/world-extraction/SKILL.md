---
name: world-extraction
description: Reconstruct a world bible from an existing book's text, extracting geography, history, cultures, rules, power structures, and sensory details. Inverse of world-building. Use when the user wants to extract world details, analyze a book's setting, reverse-engineer world building, or mentions world extraction or setting analysis.
---

# World Extraction

## Purpose

Reconstruct the world bible from a completed book, producing a document in the same format as the world-building skill's output. Every detail must be grounded in textual evidence. The result should contain enough information to write new stories set in the same world.

## Workflow

1. **Read all existing analysis** -- style guide, character sheets, plot outline, scene maps
2. **Read raw chapters** -- Focus on passages with setting description, exposition, and world-specific dialogue
3. **Compile the world bible** following the structure below
4. **Write to file** at `analysis/<book-title>/extracted/world-bible.md`
5. **Review with user**

## World Bible Structure

```markdown
# Extracted World Bible: [BOOK TITLE]

## Core Concept

One-paragraph summary of what this world is and what makes it distinctive.

## Genre and Tone

- **Genre**: Primary and subgenre
- **Comparable works**: What does this world feel like?
- **Tone**: How the world is presented (grim, whimsical, clinical, etc.)

## Geography

- **Scale**: How much of the world is revealed? (single room, city, continent, galaxy)
- **Named locations**: Every place mentioned, with description and function in the story
- **Spatial relationships**: How locations relate to each other (distances, travel times, adjacency)
- **Environment**: Climate, terrain, weather patterns mentioned
- **Evidence**: [cite descriptive passages for each location]

## History

- **Backstory depth**: How far back does the world's history extend?
- **Historical events referenced**: Timeline of past events mentioned in the text
- **Recent history**: Events leading to the story's present
- **Historical reliability**: Is the history presented as fact or filtered through unreliable sources?
- **Evidence**: [cite passages where history is revealed]

## Cultures and Societies

For each distinct culture or social group in the text:

- **Name / identifier**
- **Territory or domain**
- **Values and taboos** (stated or demonstrated)
- **Social structure / hierarchy**
- **Customs and rituals** (shown in the text)
- **Relationship to other groups**
- **Evidence**: [cite scenes showing cultural behavior]

## Power Structures

- **Government / authority**: Who holds power? How is it exercised?
- **Enforcement**: Military, police, or other enforcers
- **Economic system**: How do people make and spend money/resources?
- **Underground / shadow power**: Criminal elements, secret societies
- **Power dynamics in the story**: How do power structures affect the plot?
- **Evidence**: [cite scenes showing power in action]

## Rules of the World

- **Physics**: Anything different from our reality?
- **Magic / technology / supernatural**: Systems and their rules
  - What is possible?
  - What is impossible?
  - What are the costs and limitations?
  - How consistently are rules applied?
- **Soft vs. hard system**: Is the system clearly defined or deliberately mysterious?
- **Evidence**: [cite every scene where rules are demonstrated or stated]

## Daily Life

- **Ordinary routines**: What does a normal day look like for different characters?
- **Occupations**: Jobs and roles mentioned
- **Food and drink**: What do people eat? (specific items mentioned)
- **Clothing**: What do people wear?
- **Transportation**: How do people move around?
- **Communication**: How do people exchange information?
- **Evidence**: [cite daily-life details from the text]

## Conflict Landscape

- **Active conflicts**: Wars, tensions, competitions
- **Ideological divides**: What do people disagree about?
- **Resource scarcity**: What is in short supply?
- **Fault lines**: Where could conflict erupt that hasn't yet?
- **Evidence**: [cite scenes establishing conflict]

## Sensory Palette

- **Soundscape**: What does this world sound like? (specific sounds from the text)
- **Smellscape**: What does it smell like?
- **Visual motifs**: Recurring visual images
- **Textures**: Physical sensations emphasized
- **Taste**: Any food or taste details
- **Evidence**: [cite the strongest sensory passages]

## World-Building Technique Analysis

- **Exposition method**: How does the author deliver world information? (dialogue, narration, action, documents)
- **Information pacing**: When are world details revealed relative to the plot?
- **Show vs. tell ratio**: Does the author describe the world or let the reader experience it?
- **Iceberg ratio**: How much of the world feels implied vs. explicitly stated?
- **Consistency**: Are there any world-building contradictions?

## Gaps and Unknowns

Details the text does not provide but that a writer would need to know:
| Gap | Why It Matters | Best Guess (if any) |
|-----|---------------|---------------------|
| | | |
```

## Guidelines

- **Only extract what's in the text**: Do not fill in gaps with invention. If the book doesn't describe the economy, say "not addressed in text."
- **Track the delivery method**: Note HOW each piece of world information is delivered (direct exposition, character dialogue, environmental detail, flashback). This reveals the author's world-building technique.
- **Separate fact from character perception**: A character's claim about the world may be wrong. Note when world details come from potentially unreliable sources.
- **Flag contradictions**: If the world rules contradict themselves, document it. It may be an error or a deliberate narrative choice.

## Validation Checklist

- [ ] Every named location is catalogued with textual evidence
- [ ] All mentioned rules/systems are documented with their limitations
- [ ] Cultures and societies are described from textual behavior, not assumption
- [ ] Sensory palette includes specific quoted passages
- [ ] World-building technique analysis is included
- [ ] Gaps and unknowns are explicitly noted
- [ ] World bible is saved to `analysis/<book-title>/extracted/world-bible.md`
