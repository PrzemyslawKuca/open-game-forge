---
name: build
description: Work through the planned tasks of a game, testing each one, with the user's approval along the way or unattended overnight. Use when the user wants to build the game, continue building, resume a run, or leave the work running.
---

# Forge: build

This command changes the user's game. Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/tasks.md`
- `${CLAUDE_PLUGIN_ROOT}/core/modes.md`
- `${CLAUDE_PLUGIN_ROOT}/core/reports.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`

## 1. Ready to build

1. Read `state.md`, `plan.md`, `design.md` and, for an existing game, `game-map.md`. Without a plan, send the user to `/forge:plan` and stop.
2. Connect as the adapter describes. The open place must be the one in `state.md` `Project:`. If it differs or is unsaved and you cannot tell, ask; change nothing until the user confirms which place is the game.
3. Make the restore point from the adapter, once per run, while the user is present.

Done when the right place is confirmed and a restore point exists.

## 2. Preflight for an automatic run

Skip in supervised mode. Go through these one at a time and confirm each:

- **Studio** stays open on this place, and **Blender** too if a task needs it.
- **The computer will not sleep.**
- **Permission mode:** the user switches Claude Code to auto mode. You cannot do this for them.
- **Consents for the whole run:** list the tasks with `Needs user`, and ask which approvals they give in advance. Record them in `state.md` under `Consents:`. Publishing is never among them.
- **Keep-going goal:** give the user a command to paste, filled in for this plan:

  `/goal Every task in forge/plan.md is done, dropped or blocked with a reason, and forge/reports has this run's report. Or stop after 200 turns.`

Tell them what will be set aside, so the morning holds no surprise.

## 3. The task loop

Take the first `todo` task whose dependencies are `done`, in plan order. A
`blocked` task returns to `todo` when what blocked it is resolved.

1. Set it to `doing` in the tracker and `plan.md`.
2. Read the task, the parts of the design it names and the existing code it touches. Before anything the player sees or reads, read `forge/style.md`; for interface also `forge/hud.json` and `forge/hud.md` when they exist.
3. Load the engine's skills and best practices for it, then build. Stay inside the task; note other problems as new proposals.
4. **Test** every acceptance criterion by running the game as the adapter describes. Always check that the game starts, the console shows no errors from this work, and what worked before still works.
5. Passed: set `done` and write `Last task:` to `state.md`. Save the place as the adapter describes.

**Set a task aside** (`blocked`, with the reason) when it needs the user and no
consent covers it, when a matter of taste is open, or after two different attempts
failed. Leave the game working: undo a half-made change that breaks it. Then take
the next task that does not depend on it.

In automatic mode, do not stop to ask. Proceed on independent tasks.

## 4. Checkpoints

After each milestone, and after each task if the mode says so: play through the
milestone's "Playable after it", compare screenshots with `forge/style.md`, then
write the test report.

- **Supervised:** tell the user how to try it, and wait. Their feedback becomes changes or new tasks before going on.
- **Automatic:** continue.

## 5. Finish

When no task can be taken, write the run report, set `Stage: building`, or `done`
when every task is `done` or `dropped`, and give the user the short version: what
works, what waits for them, how to try it.

A run may be interrupted at any point. On the next start, a task left `doing` is
checked against the game first: finish it or redo it.
