# Project files

Everything Forge remembers lives in `forge/` inside the **game** folder.

```
forge/
  Home.md        start page: links to everything else
  decisions.md   every agreed assumption, with date and reason
  notes/         one note per element of the game, see obsidian.md
  Graph.canvas   the drawn graph of those notes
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

## Obsidian vault

`forge/` is an [Obsidian](https://obsidian.md) vault: the user reads and edits the
game's notes there (**Open folder as vault**). It is plain Markdown, so nothing
breaks without Obsidian. The game folder may also sit inside a vault the user
already has.

Every command that writes a note keeps these rules:

- **The user's edits win.** Read a note again before writing it, change only what needs changing, and never drop their text. Notes they added are theirs: read them when relevant, do not rewrite them.
- **Link notes** with `[[wikilinks]]`: a task to its dependencies and the design, a report to what it checked, `[[design]]` rather than a path. In a table use no `|` alias.
- **Keep file names**: commands find notes by them. In a larger vault another game may have the same names, so link with the folder, for example `[[<game folder>/forge/design]]`.
- **Edits that disagree:** when a task file and `plan.md` differ, or an approved part of the design has something no task covers, ask which holds and make them agree.
- **`Home.md`** lists the notes that exist, one line each. Create it with the first note and add new ones.
- **`decisions.md`**: when the user agrees or changes something about the game, add `- YYYY-MM-DD: what, and why ([[design]])`. A reversal is a new line, not an edit. Check it before proposing what was already rejected.
- Leave `.obsidian/` alone. Show a picture in a note with `![[name.svg]]`.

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
