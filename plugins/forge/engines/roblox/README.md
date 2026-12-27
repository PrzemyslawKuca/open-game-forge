# Roblox adapter

Status: covers what `/forge:start` needs. Other sections arrive with their commands.

Tool names below are bare; your MCP prefix may differ.

## Detection

A project is a Roblox project when `forge/state.md` says so, or when the user
wants to make a Roblox game. A folder may also hold `.rbxl` or `.rbxlx` files.

## Connection

Required: Roblox Studio with its built-in MCP server.

Check with `list_roblox_studios`.

- **One place open:** use it. Say its name.
- **Several:** ask which one.
- **None:** ask the user to open a place in Studio (a new Baseplate is fine for a new game).

In `state.md`, record the place name and ID, or the file path.

### Set up

If the tools are missing, guide the user ([official docs](https://create.roblox.com/docs/studio/mcp)):

1. Update Roblox Studio and open it.
2. Open Assistant, then **…** > **Manage MCP Servers**.
3. Turn on **Enable Studio as MCP server**.
4. Under **Quick connect**, turn on **Claude Code**.
5. Restart Studio and Claude Code.

If Claude Code is not listed, add the server by hand. Ask first, then run one of:

```bash
# macOS
claude mcp add --scope user Roblox_Studio -- /Applications/RobloxStudio.app/Contents/MacOS/StudioMCP
# Windows
claude mcp add --scope user Roblox_Studio -- cmd.exe /c '%LOCALAPPDATA%\Roblox\mcp.bat'
```

A green indicator under **Enable Studio as MCP server** shows a client is connected.

## Reading a project

Use the Studio MCP's own guidance first (`list_roblox_skills`), then read:

- `search_game_tree`: the structure. Start shallow, then go into `ServerScriptService`, `ReplicatedStorage`, `StarterGui`, `StarterPlayer` and `Workspace`.
- `script_grep`: find systems, for example `DataStore`, `leaderstats`, `RemoteEvent`, `MarketplaceService`.
- `script_read` and `inspect_instance`: details.

Read the whole of each script that owns money, saved data or purchases.

## Restore point

Run this before the first change to a game, not before reading it. Ask the user
first: saving also keeps their own unsaved edits.

- **Place from Roblox:** `save_place`. It never publishes, and adds a version to the place's version history.
- **Local file:** copy the file, then work.
- **Cannot save** (playtest running, never saved): tell the user what to do and wait.
