---
name: source-blending
description: Select and blend structural elements from one or more extracted book analyses into a derivative blueprint that maps what DNA to draw from, how far to diverge, and what to invent fresh. Use when the user wants to start a derivative work, blend influences from multiple books, create a derivative blueprint, or mentions source blending, influence mapping, or derivative planning.
---

# Source Blending

## Purpose

Take the extracted analyses of one or more books and produce a **derivative blueprint** -- a strategic document that maps exactly which elements to draw from which source, how far to diverge each element, and what to invent from scratch. This is the master plan that feeds the rest of the transmutation pipeline.

## Workflow

1. **Inventory sources** -- Read all available extracted analyses from `analysis/`
2. **Present the menu** -- Show the user what extracted elements exist across all analyzed books
3. **Gather intent** -- Ask what kind of book they want to create and what draws them to each source
4. **Generate the derivative blueprint** following the structure below
5. **Write to file** at `books/<book-title>/derivative-blueprint.md`
6. **Review with user** -- Walk through each element and confirm divergence levels

## Derivative Blueprint Structure

### Source Inventory

List every analyzed book and what extracted materials exist for it:

```markdown
## Sources

### <Book Title 1>
- [x] World Bible
- [x] Style Guide
- [x] Plot Outline
- [x] Character Sheets (N characters)

### <Book Title 2>
- [x] World Bible
- [ ] Style Guide (not extracted)
...
```

### Element Selection Map

For each creative dimension, specify the source(s) and divergence level:

```markdown
## Element Selection

| Dimension       | Source(s)           | Divergence | Notes                                    |
|-----------------|---------------------|------------|------------------------------------------|
| World Structure | Book A world bible  | High       | Keep magic-as-discipline; change all else |
| Power System    | Book A + Book B     | Medium     | Blend progression mechanics with ...      |
| Tone            | Book A style guide  | Low        | Preserve dry wit and intellectual voice   |
| POV Approach    | Book A style guide  | None       | Use third-person limited directly         |
| Character Archetypes | Book A characters | High  | Use psychological patterns, not identities|
| Plot Structure  | Book A plot outline | Medium     | Keep act timing; change all events        |
| Conflict Engine | Original            | N/A        | Invent from scratch                       |
```

### Divergence Levels

Define what each level means for this specific project:

- **None**: Use the element as-is (only for structural/technical decisions like POV, tense)
- **Low**: Same approach, different specifics (e.g., same tone family, adjusted register)
- **Medium**: Same structural principle, different execution (e.g., same act timing, different events)
- **High**: Same DNA category, fully reimagined (e.g., both have magic systems, but different rules)
- **Original**: Invented from scratch, no source material

### Originality Guardrails

For each element marked below High divergence, document:
1. What specifically you are keeping from the source
2. What specifically must change
3. The minimum number of transformations required before it qualifies as "original"

```markdown
## Guardrails

### World Structure (High Divergence from Book A)
**Keeping**: Magic as an academic discipline requiring study and practice
**Must Change**: All geography, culture names, history, specific magic rules, political structure
**Minimum Transformations**:
- [ ] Different number and type of magic branches
- [ ] Different societal relationship to magic
- [ ] Different geography (not even analogous)
- [ ] Different historical conflicts
- [ ] Different power hierarchy
```

### Thematic Intent

What is this new book *about* at its core? This cannot be borrowed -- it must be original:

```markdown
## Thematic Core
- **Central Question**: (What philosophical/human question does this book explore?)
- **Thesis**: (What does the book ultimately argue through its story?)
- **Why This Matters**: (What makes this question urgent or relevant?)
```

### Blend Notes (Multi-Source Only)

When drawing from multiple books, document how elements combine:

```markdown
## Blend Strategy

### Combining Book A's world feel with Book B's character dynamics
- Book A provides: [specific structural elements]
- Book B provides: [specific structural elements]
- Potential clash points: [where these might conflict]
- Resolution: [how to harmonize them]
```

## Guidelines

- **Theme is always original**: The thematic core of the new book must never be copied. This is the soul -- it must be born, not borrowed.
- **Structure can be studied; specifics must change**: Learning that "a time loop works well for progression fantasy" is structural wisdom. Copying the time loop is theft.
- **Name nothing the same**: No character names, place names, or proper nouns should overlap with any source material.
- **The further from the source, the better**: When in doubt, diverge more.
- **Document your reasoning**: For every element you borrow, write down WHY it works so you understand the principle, not just the execution.
- **Multiple sources dilute recognition**: Blending 3+ sources produces more original results than heavily diverging from 1.

## Validation Checklist

- [ ] Every source book's available extractions are inventoried
- [ ] Every creative dimension has a source and divergence level assigned
- [ ] Nothing below "High" divergence except structural/technical decisions
- [ ] Thematic core is documented and fully original
- [ ] Originality guardrails specify concrete transformations for each element
- [ ] Multi-source blends have clash points identified and resolved
- [ ] Blueprint is written to `books/<book-title>/derivative-blueprint.md`
