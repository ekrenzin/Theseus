# Derivative Book Creation Guide

When creating an original book derived from analyzed source material, follow this pipeline. It bridges the analysis pipeline (deconstruction) and the book creation pipeline (construction) through a transmutation layer.

## Prerequisites

- At least one analyzed book with extracted materials in `analysis/<source>/`
- Minimum required extractions: world bible, character sheets, style guide, plot outline

## Directory Structure

After transmutation, the following structure will exist under `books/`:

```
books/<book-title>/
  derivative-blueprint.md        (from source-blending)
  world/
    world-bible.md               (from world-divergence)
  characters/
    <character-name>.md           (from character-transmutation)
    ...
  style/
    style-guide.md               (from style-forging)
  plot/
    plot-outline.md              (from plot-mutation)
  chapters/                      (from existing creation pipeline)
    ch01/
      outline.md
      chapter.md
    ch02/
      outline.md
      chapter.md
    ...
```

## The Three Pipelines

```
ANALYSIS (deconstruction)     TRANSMUTATION (divergence)     CREATION (construction)
========================      ==========================     ======================
epub-ingestion                source-blending                scene-outlining
chapter-analysis              world-divergence               chapter-writing
scene-extraction              character-transmutation        character-sheet-update
style-extraction              style-forging
character-extraction          plot-mutation
plot-extraction
world-extraction
```

## Order of Operations (Transmutation Pipeline)

1. Run **source-blending** to create the derivative blueprint
   - Input: All extracted materials from `analysis/`
   - Output: `books/<book-title>/derivative-blueprint.md`
   - Decision: Which sources, what to draw, how far to diverge

2. Run **world-divergence** to create the new world
   - Input: Blueprint + source world bible(s)
   - Output: `books/<book-title>/world/world-bible.md`
   - Decision: Parallel world that shares structural DNA but is unrecognizable

3. Run **character-transmutation** to create the new cast
   - Input: Blueprint + diverged world + source character sheets
   - Output: `books/<book-title>/characters/<name>.md`
   - Decision: New characters with psychological depth rooted in new world

4. Run **style-forging** to create the new voice
   - Input: Blueprint + diverged world + source style guide(s)
   - Output: `books/<book-title>/style/style-guide.md`
   - Decision: Distinct prose voice that learns from source craft

5. Run **plot-mutation** to create the new story
   - Input: Blueprint + diverged world + transmuted characters + source plot(s)
   - Output: `books/<book-title>/plot/plot-outline.md`
   - Decision: Original plot driven by new characters in new world

6. **Hand off to the creation pipeline** for chapter production:
   a. Run **scene-outlining** for each chapter
   b. Run **chapter-writing** for each chapter
   c. Run **character-sheet-update** after each chapter

## Why This Order?

- **Blueprint first** because every other skill needs to know the divergence strategy
- **World second** because characters and plot must be rooted in a concrete setting
- **Characters third** because plot should emerge from character desires, not the reverse
- **Style fourth** because voice must match the world and characters it describes
- **Plot fifth** because it synthesizes everything: characters wanting things in a world, told in a voice
- **Chapters last** because they are the execution of everything above

## Cross-Referencing

Each transmutation skill reads the output of earlier skills:
- World divergence reads: blueprint + source world bible
- Character transmutation reads: blueprint + diverged world + source characters
- Style forging reads: blueprint + diverged world + source style guide
- Plot mutation reads: blueprint + diverged world + transmuted characters + source plot

## Originality Validation

Every transmutation skill includes its own audit. Additionally, after the full pipeline:

1. **The Bookstore Test**: Write a back-cover blurb for the derivative and the source. Would they be shelved next to each other as "similar books" or would they feel like different stories that happen to appeal to the same reader? Aim for the latter.
2. **The Fan Test**: Would a devoted fan of the source recognize the correspondence without being told? If yes, increase divergence on the most recognizable elements (usually world and characters).
3. **The Standalone Test**: If someone reads the derivative having never encountered the source, does it feel complete, original, and self-contained? This is the ultimate test.

## Comparison to Other Pipelines

| Dimension     | Analysis Pipeline   | Transmutation Pipeline  | Creation Pipeline     |
|---------------|---------------------|-------------------------|-----------------------|
| Direction     | Existing -> Data    | Data -> Diverged Data   | Data -> New Prose     |
| Input         | EPUB / raw text     | Extracted analyses      | World, chars, style, plot |
| Output        | Structured analysis | Diverged creative assets| Finished chapters     |
| Key question  | "What did they do?" | "How do we make it ours?"| "How do we write it?" |
