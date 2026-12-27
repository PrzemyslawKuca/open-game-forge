---
name: start
description: Start or resume a game project with Forge. Checks the engine connection, records the project, maps an existing game and names the next step. Use when the user wants to make a new game, improve an existing one, or continue a Forge project.
---

# Forge: start

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`: how to talk to the user.
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`: what needs the user's approval.
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`: where Forge keeps its files and the format of `state.md`.

Only Roblox is supported today. Its adapter is `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`.
If the user wants Unity, Unreal or another engine, say it is planned and stop.

## 1. Find the project

Look for `forge/state.md` in the current folder.

- **Found:** summarise it in a few lines (game, stage, next step). Do step 2, check that the open place is the one in `state.md`, then go to step 5.
- **Not found:** ask whether this folder is the game folder. Create nothing until the user agrees. The home folder, a system folder and the Forge repository are not game folders: ask for another one.

## 2. Connect the engine

Follow **Detection** and **Connection** in the adapter.

Done when you can name the one open project you will work on. Without a connection, help the user set it up and stop there: nothing else in Forge works without it.

## 3. New or existing game

Ask. An open project does not answer this: it may be an empty template.

## 4. Map an existing game

Skip for a new game.

Follow **Reading a project** in the adapter, using read-only tools, and write `forge/game-map.md` in the format from `project-files.md`.

Show the user a short summary and ask them to correct it. Done when they confirm it.

## 5. Save and hand over

Write `forge/state.md`. Then tell the user, in this order:

1. what is now known about their project,
2. the next step, from the table below,
3. whether that step is available.

| State | Next step | Command |
|---|---|---|
| no `design.md` | shape the game idea | `/forge:design` |
| design, no tasks | plan the tasks | `/forge:plan` |
| tasks left | build | `/forge:build` |

`/forge:start` is the only command available in this version. When the next step's command is missing, say so plainly and stop. The user can ask for help in ordinary conversation; present that as help outside the Forge workflow.

Blender is only needed to make models. When the user asks about models, read `${CLAUDE_PLUGIN_ROOT}/core/blender.md`.
