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

## Draw the graph

After an approved design, a confirmed game map or an approved plan, and whenever
the user asks for the graph: write or update the element notes, then draw. Drawing
is not optional; seeing it is the user's choice.

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/tools/graph.py" forge
```

`${CLAUDE_PLUGIN_ROOT}` is this plugin's folder: if the text still shows the
variable, put the full path in its place. Run it on its own, from the game folder (`python` on Windows; without Python see
[dependencies.md](dependencies.md)). Run that command whenever you
write or change element notes, before you report on them: only its own refusal or
error shows it cannot run. Never write `Graph.canvas` by hand. It writes
a drawing of the notes and their links, and reports `unlinked` notes and `broken`
links. Fix those in notes Forge wrote and run it once more; what remains, or sits
in the user's own notes, just mention. If the user rearranged the drawing, the
script leaves it alone and says so: ask before using `--replace`.

## Show it

Ask once whether they want to see it. If they asked for the graph, just show it.

1. Check Obsidian is installed, and help as [dependencies.md](dependencies.md) says.
2. See whether Obsidian already has the folder:

   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/tools/vault.py" --check forge
   ```

   On `missing`, ask once: adding it edits Obsidian's settings (a backup is kept). With their yes, have Obsidian closed (they quit it if it runs) and run the same command without `--check`. If they say no or it fails, guide them: vault switcher (bottom left), **Manage vaults**, **Open folder as vault**, pick this game's `forge` folder.
3. Open the drawing: `open "obsidian://open?path=<URL-encoded full path to forge/Graph.canvas>"` on macOS, `start "" "obsidian://open?path=..."` on Windows. Run it yourself. If Obsidian does not show the drawing, they click **Graph** in the file list.
4. Say that Obsidian's own moving graph is there too: Command palette (**Cmd+P**, Windows **Ctrl+P**), **Graph view: Open graph view**, or **Cmd+G** (Windows **Ctrl+G**).

You cannot see their screen: ask whether the graph appeared. In an automatic run,
draw and open nothing.
