---
name: plot-mutation
description: Transform an extracted plot structure into an original narrative arc that shares structural wisdom but tells a completely different story. Use when the user wants to mutate a plot, create a derivative story structure, diverge a narrative arc, or mentions plot mutation, story divergence, or narrative transmutation.
---

# Plot Mutation

## Purpose

Take an extracted plot outline, the derivative blueprint, the diverged world, and the transmuted characters, then generate an original plot that applies the source's structural intelligence to a wholly different story. The result is a plot outline in the same format as the plot-outlining skill's output.

## Workflow

1. **Read the derivative blueprint** from `books/<book-title>/derivative-blueprint.md`
2. **Read the diverged world bible** from `books/<book-title>/world/world-bible.md`
3. **Read all transmuted character sheets** from `books/<book-title>/characters/`
4. **Read source plot outline(s)** from `analysis/<source>/extracted/plot-outline.md`
5. **Extract structural DNA** from the source plot
6. **Mutate the plot** following the method below
7. **Run the originality audit**
8. **Write to file** at `books/<book-title>/plot/plot-outline.md`
9. **Review with user**

## The Mutation Method

### Phase 1: Decode the Source Plot's DNA

Before inventing anything, understand what makes the source plot work at a structural level:

```markdown
## Source Plot DNA

### Structural Skeleton
- Act count and proportions: [e.g., 4 acts at 10%/40%/30%/20%]
- Chapter count: [N]
- Tension curve shape: [e.g., steady escalation with periodic valleys]
- Information reveal pattern: [e.g., layered mysteries, each answer spawning new questions]

### Conflict Architecture
- External conflict type: [e.g., existential threat with ticking clock]
- Internal conflict type: [e.g., identity crisis forcing self-definition]
- Conflict relationship: [e.g., external forces internal growth]

### Promise/Payoff Density
- Average setups per act: [N]
- Payoff delay pattern: [e.g., short-term payoffs every 3-5 chapters, long-term every act]
- Unfired guns: [N at end of story]

### Pacing Pattern
- Action-to-reflection ratio: [e.g., 60/40]
- Breather chapter frequency: [e.g., every 4th chapter]
- Escalation rate: [e.g., tension +1 per chapter with drops every 5th]

### Subplot Strategy
- Number of active subplots: [N]
- Subplot-to-main-plot connection: [e.g., all thematically linked]
- Subplot resolution timing: [e.g., staggered across Act 3]
```

### Phase 2: Mutate the Conflict Engine

The conflict engine is the heart of plot. Mutate it first:

1. **Start from your thematic core** (from the derivative blueprint). What conflict would naturally explore this theme?
2. **Start from your characters** (from the transmuted sheets). What do they want? Where do those wants collide?
3. **Start from your world** (from the diverged world bible). What constraints and pressures does this world impose?
4. **Let these three forces generate the central conflict.** Do NOT reverse-engineer from the source.

```markdown
## New Conflict Engine
- External: [emerges from world + character desires]
- Internal: [emerges from character wound + thematic question]
- Thematic: [the question the story argues about through action]
- Relationship to source: [e.g., "Source used existential threat; we use ideological war"]
```

### Phase 3: Apply Structural Wisdom

Now use the source's structural DNA as engineering principles -- not as a blueprint:

#### Act Structure
- **Keep**: The proportions if they work for your story's pacing
- **Mutate**: The specific beats. If the source's Act 1 is "protagonist enters new environment and discovers hidden danger," yours might be "protagonist loses their environment and must build something new"
- **Ask**: Does your conflict engine demand different proportions? If yes, follow your story.

#### Tension Curve
- **Keep**: The general shape if it serves your genre
- **Mutate**: What creates the tension. The source's tension comes from [X]; yours comes from [Y].
- **Invent**: Your own valley/peak pattern based on your specific plot events

#### Information Architecture
- **Keep**: The reveal strategy type (layered mystery, dramatic irony, etc.) if it fits
- **Mutate**: What information is hidden and why
- **Ask**: Does your thematic core require a different information relationship with the reader?

#### Promise/Payoff System
- **Keep**: The density (how many setups per act)
- **Mutate**: What gets set up and paid off
- **Invent**: Your own signature payoff style (emotional gut-punch? intellectual click? cathartic release?)

#### Subplot Strategy
- **Keep**: The number and weaving pattern
- **Mutate**: What the subplots are about
- **Ensure**: Every subplot connects to the thematic core

### Phase 4: Build the Chapter Map

Generate the chapter-by-chapter breakdown:

```markdown
## Chapter Breakdown

| Ch  | Title | Key Event | POV | Plot Beat | Tension | Subplot(s) |
|-----|-------|-----------|-----|-----------|---------|------------|
| 1   | ...   | ...       | ... | Act 1: ...| 3/10    | ...        |
```

### Phase 5: Map Character Arcs onto Plot

For each major character, trace their arc through the chapter map:

```markdown
## Character Arc Map

### [Character Name]
- Act 1: [starting state] -> [inciting change]
- Act 2A: [pursuit] -> [first major setback]
- Act 2B: [dark night / transformation] -> [breakthrough]
- Act 3: [climactic test] -> [resolution state]
- Arc relationship to theme: [how this arc argues for/against the thematic thesis]
```

### Phase 6: Build the Promise/Payoff Ledger

Track every narrative promise and its planned payoff:

```markdown
## Promises and Payoffs

| Setup (Ch) | Promise                        | Payoff (Ch) | Type              |
|------------|--------------------------------|-------------|-------------------|
| 1          | [mysterious element introduced] | 12          | Reveal            |
| 3          | [skill learned]                | 22          | Crisis application |
```

## The Originality Audit

After completing the plot outline, test it:

1. **Synopsis Test**: Write a one-paragraph synopsis of your plot and the source plot. If they sound like the same story, diverge the conflict engine further.
2. **Beat Test**: Compare your chapter beat map to the source's. If more than 30% of beats have a clear 1:1 correspondence, mutate those beats.
3. **Arc Test**: Compare each character's arc trajectory to their source counterpart's. If the trajectory is the same (even with different events), shift the arc direction.
4. **Surprise Test**: Would a reader who knows the source be able to predict your plot's major turns? If yes, add at least 2 structural surprises that break the pattern.
5. **Theme Test**: Does your plot argue for a different thesis than the source? If the themes are too similar, the plots will feel derivative regardless of surface changes.
6. **Standalone Test**: If someone reads your plot outline having never encountered the source, does it feel complete and original? If it only makes sense as "a version of X," you haven't diverged enough.

## Guidelines

- **Plot follows character and world**: The best derivative plots are generated by putting transmuted characters in a diverged world and asking "what would happen?" Not by reskinning source events.
- **Structural wisdom is transferable; events are not**: "Escalate tension every 3 chapters with valleys every 5th" is engineering wisdom. "Protagonist discovers time loop in chapter 3" is a specific event.
- **Theme is the deepest divergence**: Two plots can have identical structures and feel completely different if they explore different themes. Theme is your strongest originality lever.
- **Let the plot surprise you**: If the diverged world and transmuted characters generate a plot that looks nothing like the source's structure, follow your story. The source's structure was wisdom, not law.
- **Every event must be character-driven**: If a plot event only exists because the source had an equivalent event, cut it. Every beat must be caused by a character's decision in your world.

## Validation Checklist

- [ ] Source plot DNA is fully decoded (structure, conflict, pacing, promises)
- [ ] Conflict engine emerges from new characters + world + theme, not from source events
- [ ] Act structure proportions are justified for THIS story
- [ ] Chapter beat map is complete
- [ ] Character arcs are mapped onto plot beats
- [ ] Promise/payoff ledger accounts for every setup
- [ ] Originality Audit passes (all 6 tests)
- [ ] Plot outline follows the plot-outlining skill's format
- [ ] Plot outline is written to `books/<book-title>/plot/plot-outline.md`
