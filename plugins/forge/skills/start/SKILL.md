---
name: start
description: Start or resume a game project with Forge. Checks the engine connection, records the project, maps an existing game and names the next step. Use when the user wants to make a new game, improve an existing one, continue a Forge project, or see the game's graph in Obsidian.
---

# Forge: start

`start` only reads the game and writes only in `forge/`. The one exception: saving
their place, with their yes, in order to open another one.

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`: how to talk to the user.
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`: what needs the user's approval.
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`: where Forge keeps its files and the format of `state.md`.

Only Roblox is supported today. Its adapter is `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`.
If the user wants Unity, Unreal or another engine, say it is planned and stop.

If the user only wants the game's graph and `forge/state.md` exists, follow
`${CLAUDE_PLUGIN_ROOT}/core/obsidian.md` and stop: no engine connection is needed.

## 1. Find the project

Look for `forge/state.md` in the current folder.

- **Found:** summarise it in a few lines (game, stage, next step). Do step 2 and compare the open project with `state.md`. If they differ, say which two they are and offer to open the recorded one yourself (**Opening places** in the adapter); leave `state.md` as it is. If they match, go to step 5, or to step 4 when the game is existing and has no confirmed map.
- **Not found:** ask whether this folder is the game folder. Create nothing until the user agrees. The home folder, a system folder and the Forge repository are not game folders: ask the user to open Claude Code in another folder and run `/forge:start` there.

## 2. Connect the engine

Follow **Detection** and **Connection** in the adapter.

Done when the user has confirmed which open project is theirs. Without a connection, help the user set it up. Mapping, building and playing wait
for it; for a new game the idea, design and plan only write in `forge/`, so they go
on if the user would rather connect later.

## 3. New or existing game

Ask. An open project does not answer this: it may be an empty template. For a new game, if the open project already has scripts or players, ask whether to build on it or open an empty one.

Then write `forge/state.md`, so an interrupted run can resume.

## 4. Map an existing game

Skip for a new game.

Follow **Reading a project** in the adapter, using read-only tools, and write `forge/game-map.md` in the format from `project-files.md`. If that file already exists, update it and keep the user's corrections.

Show the user a short summary and ask them to correct it. Done when they confirm it; then add `Map: confirmed` to `state.md`. Write
element notes for what you found and offer the graph, as
`${CLAUDE_PLUGIN_ROOT}/core/obsidian.md` describes.

## 5. Save and hand over

Update `forge/state.md`, and `forge/Home.md` as `project-files.md` describes. The
first time, tell the user they can open `forge/` as a vault in Obsidian. Then tell
the user, in this order:

1. what is now known about their project,
2. the next step, from the table below, and then start it (see **Moving on** in `conversation.md`),
3. what they can also ask for, in one line.

| State | Next step | Command |
|---|---|---|
| no `design.md`, or one with `Status: draft` | shape the game idea | `/forge:design` |
| approved design of a new game, no `Prototype` verdict and no `plan.md` | try the idea (optional) | `/forge:prototype` |
| `Prototype: change` or `drop`, no `plan.md` | rework the idea, once the user wants to | `/forge:design` |
| no `plan.md`, or an approved feature it does not cover | plan the tasks | `/forge:plan` |
| `doing` tasks, or `todo` tasks whose dependencies are `done` | build | `/forge:build` |
| only `blocked` tasks, or tasks waiting on them | tell the user what blocks them and wait | none |
| all tasks `done` or `dropped`, no playtest report | test and balance | `/forge:playtest` |
| playtest done, no `Audit:` | check security, saving and performance | `/forge:audit` |
| audit done, no `Publish:` | prepare the release | `/forge:publish` |
| `Publish: prepared` | finish the release with the checklist in `forge/release/` | `/forge:publish` |
| `Publish: done` | see how players behave | `/forge:analytics` |

Also available when the user asks, at any point after the design: `/forge:economy` (balance), `/forge:hud` (interface), `/forge:model`, `/forge:animate`, `/forge:audio`, `/forge:effects` and `/forge:localize`. Present work outside these commands as help outside the Forge workflow.

Blender is only needed to make models. When the user asks about models, read `${CLAUDE_PLUGIN_ROOT}/core/blender.md`.
