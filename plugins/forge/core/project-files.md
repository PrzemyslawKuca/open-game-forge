# Project files

Everything Forge remembers lives in `forge/` inside the **game** folder.

```
forge/
  state.md       where the project is
  game-map.md    existing games only
  design.md      written by /forge:design
  style.md       style guide, read before making anything visible (see taste.md)
  economy.json   the economy model, written by /forge:economy
  hud.json       interface layout, written by /forge:hud, explained in hud.md
  plan.md        milestones and task index, written by /forge:plan
  references/    the user's screenshots, art and models
  assets.md      models and sounds added: source, ID, creator
  localization.csv  translations
  release/       drafts and checklist from /forge:publish
  tasks/         local tracker only
  reports/       test and run reports
```

## state.md

```markdown
# Forge state

- Game: <name>
- Engine: roblox
- Project: <what identifies it to the engine adapter>
- Type: new | existing
- Language: <language of the conversation>
- Stage: started | designed | planned | building | done
- Map: confirmed (existing games, once the user confirms it)
- Mode: supervised per milestone | supervised per task | automatic (set by /forge:plan)
- Tracker: jira | github | local (set by /forge:plan)
- Demo place: <where /forge:prototype built>
- Prototype: continue | change | drop
- Last task: <last finished task>
- Audit: <date of the last audit>
- Publish: prepared <date> | done
- Consents: <approvals given for an unattended run, with date>
- Next: <one sentence>
- Updated: <YYYY-MM-DD>
```

## game-map.md

Short enough to read in two minutes. Facts seen in the project, with the path of
each script or object. Mark a guess as a guess.

```markdown
# Game map

## What the game is
## Systems            (name, where it lives, what it does)
## Economy            (currencies, how they are earned and spent, key numbers)
## Saved data
## Interface
## Code style         (structure and naming to follow)
## Not examined
```
