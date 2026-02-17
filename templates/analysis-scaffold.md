# Book Analysis Setup Guide

When analyzing an existing book (EPUB), follow this pipeline. It is the inverse of the book creation pipeline.

## Prerequisites

Install EPUB extraction dependencies:

```bash
pip install ebooklib beautifulsoup4 markdownify
```

## Directory Structure

After analysis, the following structure will exist under `analysis/`:

```
analysis/<book-title>/
  metadata.md                  (from epub-ingestion)
  chapter-manifest.md          (from epub-ingestion)
  raw-chapters/                (from epub-ingestion)
    ch01-<title>.md
    ch02-<title>.md
    ...
  extracted/
    world-bible.md             (from world-extraction)
    style-guide.md             (from style-extraction)
    plot-outline.md            (from plot-extraction)
    characters/                (from character-extraction)
      census.md
      <character-name>.md
      ...
    chapters/                  (from chapter-analysis + scene-extraction)
      ch01/
        analysis.md
        scene-map.md
      ch02/
        analysis.md
        scene-map.md
      ...
```

## Order of Operations (Inverse Pipeline)

The creative pipeline builds: world -> characters -> style -> plot -> scenes -> chapters

The analysis pipeline deconstructs: chapters -> scenes -> style -> characters -> plot -> world

1. Run **epub-ingestion** to extract raw chapters and scaffold the analysis directory
2. Run **chapter-analysis** on each chapter to analyze prose technique
3. Run **scene-extraction** on each chapter to map scene structure
4. Run **style-extraction** to reverse-engineer the style guide from all chapters
5. Run **character-extraction** to build character sheets from textual evidence
6. Run **plot-extraction** to map the full plot structure
7. Run **world-extraction** to reconstruct the world bible

## Why This Order?

- **Chapters first** because the raw text is the primary source material
- **Scenes second** because scene structure informs everything downstream
- **Style third** because prose patterns become clear after reading many chapters
- **Characters fourth** because character profiles require understanding voice (from style) and behavior (from scenes)
- **Plot fifth** because plot structure requires knowing characters, scenes, and their connections
- **World last** because the world bible is a synthesis of everything -- it draws from all prior analysis

## Cross-Referencing

Each skill reads the output of earlier skills. This is intentional:

- Scene extraction uses chapter analysis
- Style extraction uses chapter analyses
- Character extraction uses scene maps and chapter analyses
- Plot extraction uses scene maps, character sheets, and chapter analyses
- World extraction uses everything

## Output Comparison

Every extracted document uses the same format as its creative counterpart:
| Analysis Skill | Creative Skill | Same Format? |
|---------------|---------------|--------------|
| chapter-analysis | chapter-writing | Analysis mirrors the writing checklist |
| scene-extraction | scene-outlining | Identical scene map structure |
| style-extraction | language-styling | Identical style guide structure |
| character-extraction | character-design | Same character sheet template |
| plot-extraction | plot-outlining | Identical plot outline structure |
| world-extraction | world-building | Identical world bible structure |

This means you can directly compare an extracted analysis against an authored blueprint, or use extracted materials as the foundation for writing new material in the same style/world.
