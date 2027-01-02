# The game's graph in Obsidian

Rules for the notes themselves are in [project-files.md](project-files.md).

## Element notes

`forge/notes/` holds one short note for each thing the game is made of: mechanic,
currency, place, character or creature, item, system, screen. This is what makes
the graph show the game.

```markdown
# <Name>

#mechanic

<One or two sentences. Details stay in the design.>

Links: [[<related note>]], [[<related note>]]
```

The tag is one of `#mechanic`, `#currency`, `#place`, `#character`, `#item`,
`#system`, `#screen`. Link what really affects each other: what earns a currency,
what spends it, where a creature lives, which screen shows it. No note is left
without a link. `Home.md` lists them by kind.

`design.md` stays what commands read; where a note and the design disagree, ask
which holds.

## Offer to show it

After an approved design, a confirmed game map or an approved plan, write or
update the element notes, then ask once whether the user wants to see the graph.
On no, carry on and do not ask again in this session.

On yes:

1. Check Obsidian is installed, and help as [dependencies.md](dependencies.md) says.
2. The first time, the folder has to be added by hand: in Obsidian open the vault switcher (bottom left), **Manage vaults**, **Open folder as vault**, and pick this game's `forge` folder. Give the full path.
3. Open the start page: `open "obsidian://open?path=<URL-encoded full path to forge/Home.md>"` on macOS, `start "" "obsidian://open?path=..."` on Windows. This works only for a folder Obsidian already knows.
4. Tell them to open the graph: Command palette (**Cmd+P**, Windows **Ctrl+P**), then **Graph view: Open graph view**.

You cannot see their screen: ask whether the graph appeared. In an automatic run,
write the notes and open nothing.
