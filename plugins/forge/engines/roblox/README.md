# Roblox adapter

Connection, projects, building and playtesting are here. Read a topic file only when
the command needs it:

| Topic | File |
|---|---|
| models | [models.md](models.md) |
| animation | [animation.md](animation.md) |
| sound | [audio.md](audio.md) |
| light and effects | [effects.md](effects.md) |
| translation | [localization.md](localization.md) |
| security, saved data, performance | [audit.md](audit.md) |
| release | [publishing.md](publishing.md) |
| player data | [analytics.md](analytics.md) |

The documentation facts in the topic files were read on 2026-12-30 and have not
been tried in a game. Roblox's own skills (`list_roblox_skills`) go further; load
the ones named.

Tool names below are bare; your MCP prefix may differ.

## Detection

A project is a Roblox project when `forge/state.md` says so, when the user
wants to make a Roblox game, or when the folder holds `.rbxl` or `.rbxlx` files.

## Connection

Required: Roblox Studio with its built-in MCP server.

Check with `list_roblox_studios`.

- **One place open:** say its name and ask the user to confirm it is the game.
- **Several:** ask which one.
- **None:** start Studio yourself (`open -a RobloxStudio` on macOS) and check again. If it still does not appear, Studio is missing or its MCP server is off: see **Set up**.

## Opening places

Open places yourself; do not ask the user to click through Studio.

- `list_place` shows recent, local and owned places and `templates`; `open_place` opens one. A template such as Baseplate gives a new, unsaved place.
- Both work only from the start page. Before `close_place`, ask, then `save_place` (after the restore-point rules, if this is their first save). Close **only** when it answers `Saved` or `NotNeeded`. Anything else means leave the place open and have them save it.
- For a new game, open a Baseplate and continue. The one thing left to the user: saving a never-saved place to Roblox the first time, when `save_place` answers `NeedsUserAction`.

In `state.md`, record the place name and ID, or the file path. A place that was never
saved has neither: record its name, suggest saving it to Roblox, and on resume ask the
user to confirm it is the same one. Saving gives it a new name or ID: once the user
confirms it is the same game, write those to `Project:`.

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

## Web API

`open_cloud_invoke` acts on the user's live account. Forge sends only `GET`. The
two exceptions: an asset upload the user approved ([models.md](models.md),
Uploading), and the analytics query, a `POST` that only reads. Other methods can
change live settings or create paid items. Never ask for an API key.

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

## Playtesting

Load the fitting skills from `list_roblox_skills` first (debugging, device simulator).

| Need | Tool |
|---|---|
| start and stop | `start_stop_play`; `get_studio_state` for the current mode |
| move | `character_navigation`, to a position or instance |
| press and click | `user_keyboard_input`, `user_mouse_input` |
| see | `screen_capture` on `Client` |
| errors | `get_console_output` |
| read values | `execute_luau` on `Server` or `Client`; writes only as the command allows |

In a playtest, `execute_luau` targets only `Server` or `Client`. `Edit` stays
available during Play and its changes are kept, so never use it while playing.

- **Saved data:** by default Studio cannot reach data stores. With **Enable Studio Access to API Services** (File > Experience Settings > Security) a playtest uses the live game's data ([data stores](https://create.roblox.com/docs/en-us/cloud-services/data-stores)). Ask the user whether it is on. On: the tester may not be a new player, and anything changed can be saved; suggest a separate test copy. Off: saving fails and progress cannot be checked.
- **Purchases:** what a Studio purchase prompt charges or grants is not verified here. Do not confirm one without approval.
- **More players:** **Server & Clients** in the testing modes runs several clients, started by the user ([testing modes](https://create.roblox.com/docs/en-us/studio/testing-modes)). The tools here are used with one, so multiplayer stays unchecked unless tried.
- **Devices:** the user can switch the [device simulator](https://create.roblox.com/docs/en-us/studio/device-simulator) and [controller emulator](https://create.roblox.com/docs/en-us/studio/controller-emulator); a skill from `list_roblox_skills` may drive the former. Emulated input is not a real device.

## Reading a project

Use the Studio MCP's own guidance first (`list_roblox_skills`), then read:

- `search_game_tree`: the structure. Start shallow, then go into `ServerScriptService`, `ServerStorage`, `ReplicatedStorage`, `ReplicatedFirst`, `StarterGui`, `StarterPlayer` and `Workspace`.
- `script_grep`: find systems, for example `DataStore`, `leaderstats`, `RemoteEvent`, `MarketplaceService`.
- `script_read` and `inspect_instance`: details.

Search and tree results are capped. When one is cut off, narrow the query and repeat;
list anything you did not cover under **Not examined** in the map.

Read the whole of each script that owns money, saved data or purchases.

## Demo place

Make it yourself (**Opening places**): open the Baseplate template in a Studio
window that shows the start page. If the only window holds their game, close it
as **Opening places** says, open the template, and reopen the game afterwards.

A demo place passes the check when it is in Edit mode and `script_grep` and
`search_game_tree` show only the template's content. If it holds anything else,
show what and ask. Pass its `studio_id` on every call, so nothing reaches another
open place.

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

**Playtesting** below applies to every Play, including its limits on saved data,
purchases and `Edit`.

Make changes in Edit mode, never while playing. Save with `save_place` after a finished task; it cannot
save during a playtest and it never publishes. A script capability, asset upload or
HTTP permission that is missing needs the user.

## Restore point

Run this before the first change to a game, not before reading it. Ask the user
first: saving also keeps their own unsaved edits.

- **Place from Roblox:** `save_place`. It never publishes, and adds a version to the place's version history.
- **Local file:** `save_place`, which writes the file, then copy it and work.
- **Cannot save** (playtest running, never saved): tell the user what to do and wait.
