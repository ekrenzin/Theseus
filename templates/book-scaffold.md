# New Book Setup Guide

When starting a new book, create the following directory structure under `books/`:

```
books/your-book-title/
  world/
    world-bible.md
  characters/
    (one file per character)
  style/
    style-guide.md
  plot/
    plot-outline.md
  chapters/
    ch01/
      outline.md
      chapter.md
    ch02/
      outline.md
      chapter.md
    ...
```

## Order of Operations

1. Run the **world-building** skill to generate `world/world-bible.md`
2. Run the **character-design** skill for each major character to generate files in `characters/`
3. Run the **language-styling** skill to generate `style/style-guide.md`
4. Run the **plot-outlining** skill to generate `plot/plot-outline.md`
5. For each chapter:
   a. Run **scene-outlining** to generate `chapters/chNN/outline.md`
   b. Run **chapter-writing** to generate `chapters/chNN/chapter.md`
   c. Run **character-sheet-update** to update all affected character files in `characters/`
