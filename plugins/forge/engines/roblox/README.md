# Roblox adapter

Status: covers what the stage 1 commands need. Other sections arrive with their commands.

Tool names below are bare; your MCP prefix may differ.

## Detection

A project is a Roblox project when `forge/state.md` says so, when the user
wants to make a Roblox game, or when the folder holds `.rbxl` or `.rbxlx` files.

## Connection

Required: Roblox Studio with its built-in MCP server.

Check with `list_roblox_studios`.

- **One place open:** say its name and ask the user to confirm it is the game.
- **Several:** ask which one.
- **None:** ask the user to open a place in Studio (a new Baseplate is fine for a new game). If one is already open, check that **Enable Studio as MCP server** is on.

In `state.md`, record the place name and ID, or the file path. A place that was never
saved has neither: record its name, suggest saving it to Roblox, and on resume ask the
user to confirm it is the same one.

### Set up

If the tools are missing, guide the user ([official docs](https://create.roblox.com/docs/studio/mcp)):

1. Update Roblox Studio and open it.
2. Open Assistant, then **…** > **Manage MCP Servers**.
3. Turn on **Enable Studio as MCP server**.
4. Under **Quick connect**, turn on **Claude Code**.
5. Restart Studio and Claude Code.

Before they restart, tell the user to come back to the same game folder, start
Claude Code the same way as now and run `/forge:start` again.

If Claude Code is not listed, add the server by hand. Ask first, then run one of:

```bash
# macOS
claude mcp add --scope user Roblox_Studio -- /Applications/RobloxStudio.app/Contents/MacOS/StudioMCP
# Windows (not yet tested; run in cmd or PowerShell)
claude mcp add --scope user Roblox_Studio -- cmd.exe /c "%LOCALAPPDATA%\Roblox\mcp.bat"
```

A green indicator under **Enable Studio as MCP server** shows a client is connected.

## Design facts

Before stating what Roblox supports on a device, or what it allows a game to sell,
call `get_best_practices` and load the fitting skill from `list_roblox_skills`.
If you cannot, say the point is unverified.

## Interface and devices

Call `get_best_practices` for current input and interface APIs before writing any.
Sources: [adaptive design](https://create.roblox.com/docs/en-us/production/publishing/adaptive-design),
[on-screen containers](https://create.roblox.com/docs/en-us/ui/on-screen-containers),
[console guidelines](https://create.roblox.com/docs/en-us/production/publishing/console-guidelines).

- Every action works by touch, keyboard and mouse, and gamepad. Gamepad and keyboard need visible focus.
- Branch on `UserInputService.PreferredInput` for prompts and layouts, not on guesses about the device.
- Size with scale and constraints; keep interactive `ScreenGui`s inside `CoreUISafeInsets` (the default).
- Some televisions cut off the edges: keep important things inside the TV-safe area.

Verify with Studio's device and controller emulators.

## Reading a project

Use the Studio MCP's own guidance first (`list_roblox_skills`), then read:

- `search_game_tree`: the structure. Start shallow, then go into `ServerScriptService`, `ServerStorage`, `ReplicatedStorage`, `ReplicatedFirst`, `StarterGui`, `StarterPlayer` and `Workspace`.
- `script_grep`: find systems, for example `DataStore`, `leaderstats`, `RemoteEvent`, `MarketplaceService`.
- `script_read` and `inspect_instance`: details.

Search and tree results are capped. When one is cut off, narrow the query and repeat;
list anything you did not cover under **Not examined** in the map.

Read the whole of each script that owns money, saved data or purchases.

## Demo place

The user opens it: **File** > **New** > **Baseplate**. Do not close or replace the
place they have open; Studio can have both.

Call `list_roblox_studios` and pick the new one. It passes the check when it is in
Edit mode and `script_grep` and `search_game_tree` show only the template's
content. If it holds anything else, show what and ask. Pass its `studio_id` on
every call, so nothing reaches another open place.

Record it in `state.md` as `Demo place:`. `Project:` stays the real game.

## Building

Load the fitting skills from `list_roblox_skills` and call `get_best_practices`
before writing code. Use `multi_edit` for scripts and `execute_luau` for parts.
Server scripts go in `ServerScriptService`, client scripts in
`StarterPlayer.StarterPlayerScripts`, interface in `StarterGui`.

## Running

`start_stop_play` to start, `get_console_output` for errors,
`character_navigation` and the input tools to play, `screen_capture` to look, then
stop the playtest.

Make changes in Edit mode. Save with `save_place` after a finished task; it cannot
save during a playtest and it never publishes. A script capability, asset upload or
HTTP permission that is missing needs the user.

## Restore point

Run this before the first change to a game, not before reading it. Ask the user
first: saving also keeps their own unsaved edits.

- **Place from Roblox:** `save_place`. It never publishes, and adds a version to the place's version history.
- **Local file:** copy the file, then work.
- **Cannot save** (playtest running, never saved): tell the user what to do and wait.
