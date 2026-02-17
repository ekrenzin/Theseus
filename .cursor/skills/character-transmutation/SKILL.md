---
name: character-transmutation
description: Transform extracted character psychological patterns and relationship dynamics into entirely new, original characters. Preserves depth and structural roles while creating fresh identities. Use when the user wants to transmute characters, create derivative characters, build a new cast from source patterns, or mentions character transmutation or cast divergence.
---

# Character Transmutation

## Purpose

Take extracted character sheets and the derivative blueprint, then generate original characters that carry the psychological depth and relational complexity of the source cast without being recognizable as derivatives. The result is a set of character sheets in the same format as the character-design skill's output.

## Workflow

1. **Read the derivative blueprint** from `books/<book-title>/derivative-blueprint.md`
2. **Read the diverged world bible** from `books/<book-title>/world/world-bible.md`
3. **Read source character sheets** from `analysis/<source>/extracted/characters/`
4. **Extract relational architecture** -- Map the source cast's structural dynamics
5. **Transmute each character** following the method below
6. **Run the differentiation audit** against source AND against each other
7. **Write to files** at `books/<book-title>/characters/<character-name>.md`
8. **Review with user**

## The Transmutation Method

### Phase 1: Decode the Source Cast Architecture

Before creating any individual character, map the source cast as a system:

```markdown
## Source Cast Architecture

### Functional Roles
| Role                  | Source Character | Story Function                        |
|-----------------------|-----------------|---------------------------------------|
| Protagonist           | [name]          | [what they drive in the plot]         |
| Mentor                | [name]          | [what they teach/withhold]            |
| Antagonist            | [name]          | [what they oppose/threaten]           |
| Mirror                | [name]          | [what contrast they provide]          |
| Catalyst              | [name]          | [what change they force]              |
| Emotional anchor      | [name]          | [what stability they provide]         |

### Tension Web
Map every active tension between source characters:
- [A] vs [B]: tension type (ideological, personal, competitive, etc.)
- [A] vs [C]: ...

### Arc Pattern
How do the source arcs relate to each other?
- Parallel arcs: [characters who grow in similar directions]
- Opposing arcs: [characters whose growth creates conflict]
- Dependent arcs: [character whose growth requires another's change]
```

### Phase 2: Transform Functional Roles

You may keep the same number and type of functional roles, OR you may:
- **Merge roles**: Two source characters become one complex character
- **Split roles**: One source character's functions split across two new characters
- **Shift roles**: A mentor archetype becomes a rival archetype who teaches through opposition

Document every role transformation:

```markdown
## Role Transformations
| Source Role(s)         | New Role           | Transformation Rationale              |
|------------------------|--------------------|---------------------------------------|
| Protagonist (loner)    | Protagonist (pair) | Split internal/external conflict       |
| Mentor + Antagonist    | Mentor-Antagonist  | Merge into morally complex guide       |
```

### Phase 3: Transmute Individual Characters

For each new character, follow this process:

#### 3a: Identify the Source Pattern (Do NOT Copy)

```markdown
Source Pattern: [Source character name]
- Core Drive: [source's core drive]
- Wound Type: [category, not specifics -- e.g., "abandonment wound" not "left by mother at age 6"]
- Mask Strategy: [category -- e.g., "intellectual superiority as defense"]
- Arc Direction: [category -- e.g., "isolation to connection"]
```

#### 3b: Rotate the Pattern

Apply at least 3 of these transformations:

1. **Drive Rotation**: Keep the drive category but change the object. (Recognition-seeking stays, but seeking it from peers instead of family.)
2. **Wound Transplant**: Same wound category, completely different specific event rooted in your new world.
3. **Mask Inversion**: If the source masks with aggression, try masking with charm. If withdrawn, try performative.
4. **Contradiction Shift**: Move the contradiction to a different axis. If the source contradicts stated bravery with private fear, try contradicting stated compassion with private ruthlessness.
5. **Breaking Point Relocation**: Change what triggers the mask collapse. Different stimulus, different context.
6. **Social Position Swap**: Change class, background, education level, access to power.
7. **Relationship to Power**: Change whether they have it, want it, fear it, or reject it.
8. **Gender/Age/Background**: Change demographics to force different social dynamics.

#### 3c: Root in the New World

Every personality element must connect to the diverged world:
- The wound must come from something that could happen in THIS world
- The mask must be shaped by THIS culture's expectations
- The drive must aim at something THIS world values or withholds
- The speech pattern must come from THIS world's linguistic landscape

#### 3d: Generate the Character Sheet

Use the template at `templates/character-sheet.md`. Fill every field. The sheet must stand alone -- someone who has never read the source should find this character completely original.

### Phase 4: Rebuild the Tension Web

After creating all characters, map the new tension web:

```markdown
## New Tension Web
- [New A] vs [New B]: [tension type and specific source of friction]
- ...

## Tension Web Comparison
| Source Tension          | New Tension              | Transformation              |
|------------------------|--------------------------|------------------------------|
| A vs B (competitive)    | X vs Y (ideological)     | Same energy, different axis  |
```

Verify: Does the new tension web have at least as many active tensions as the source? If not, add friction.

## The Unrecognizability Audit

After generating all characters, test each one:

1. **Name Test**: Does the name share linguistic roots with the source name? If yes, rename.
2. **Pitch Test**: If you described this character in one sentence, would someone think of the source character? If yes, add more transformations.
3. **Voice Test**: Read 3 sample dialogue lines. Do they sound like the source character? If yes, redesign speech patterns.
4. **Arc Test**: Is the character's growth trajectory a recognizable echo of the source? If yes, shift the arc direction.
5. **Role Test**: If you listed this character's functional role, would it map 1:1 to a source character? If yes, merge or split roles.
6. **Fan Test**: Would a devoted fan of the source book recognize the correspondence? If yes, you haven't transmuted enough.

## Guidelines

- **Psychology is universal; specifics are not**: "A character driven by need for control after a traumatic loss" is a human pattern. "A telepathic introvert in a time loop who builds shaping skills to feel safe" is a specific execution. Use the former; invent the latter.
- **Relationships matter more than individuals**: The tension web is the real engine. Get the dynamics right and individual characters gain depth automatically.
- **World shapes character**: Root every character in the diverged world. If you could transplant them to the source world without changing anything, you haven't rooted them deeply enough.
- **Speech is the fingerprint**: Voice is the most recognizable trait. Diverge speech patterns aggressively.
- **Don't copy flaws**: "Antisocial but secretly caring" is a specific flaw profile. Extract the *type* (masked vulnerability) and find a different expression.
- **Merge and split freely**: You do not need a 1:1 mapping between source and new characters. The best derivatives remix the cast structure.

## Validation Checklist

- [ ] Source cast architecture is mapped (roles, tensions, arc patterns)
- [ ] Role transformations are documented with rationale
- [ ] Each character has at least 3 transformations applied
- [ ] Each character is rooted in the diverged world (wound, mask, drive all connect)
- [ ] New tension web has at least as many active tensions as source
- [ ] Unrecognizability Audit passes for all characters (all 6 tests)
- [ ] Character sheets use the standard template
- [ ] Character-design skill's Uniqueness Mandate passes for all new characters
- [ ] All sheets written to `books/<book-title>/characters/`
