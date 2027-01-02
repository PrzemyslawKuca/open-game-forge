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
- `${CLAUDE_PLUGIN_ROOT}/core/parallel.md`
- `${CLAUDE_PLUGIN_ROOT}/core/reports.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- `${CLAUDE_PLUGIN_ROOT}/core/changing-the-game.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`

## 1. Ready to build

1. Read `state.md`, `plan.md`, `design.md` and, for an existing game, `game-map.md`. Without a plan, do `forge:plan` first, then come back.
2. Connect as the adapter describes, then do **Before the first change** from `changing-the-game.md`, once per run.
3. Clear `Consents:` in `state.md`: approvals from an earlier run do not carry over.

4. Where a task file and `plan.md` disagree, ask which holds before taking tasks.

Done when the right place is confirmed, a restore point exists and saved data is settled.

## 2. Preflight for an automatic run

Skip in supervised mode. Go through these one at a time and confirm each:

- **Studio** stays open on this place, and **Blender** too if a task needs it.
- **The computer will not sleep.**
- **Saved data:** data store access is off, or this is a test copy. Otherwise do not start an automatic run.
- **Playing the game:** the run presses Play after tasks and playtests each milestone. Ask for that now.
- **Permission mode:** the user switches Claude Code to auto mode. You cannot do this for them.
- **Consents for the whole run:** list the tasks with `Needs user`, and ask which approvals they give in advance. Record them in `state.md` under `Consents:`. Publishing is never among them.
- **Keep-going goal:** give the user a command to paste, filled in for this plan:

  `/goal Every task in forge/plan.md is done, dropped, blocked with a reason, or waiting on a blocked or dropped task, and forge/reports has this run's report. Or stop after 200 turns.`

Tell them what will be set aside, so the morning holds no surprise.

## 3. The task loop

Take the first `todo` task whose dependencies are `done`, in plan order. A
`blocked` task returns to `todo` when what blocked it is resolved.

When several tasks are ready and change different parts of the game, build them
together: **Building in waves** in `parallel.md`. The steps below then apply to
each task. In supervised-per-task mode, take one at a time.

1. Set it to `doing` in the tracker and `plan.md`.
2. Read the task, the parts of the design it names and the existing code it touches. Before anything the player sees or reads, read `forge/style.md`; for interface also `forge/hud.json` and `forge/hud.md` when they exist.
3. Load the engine's skills and best practices for it, then build as `changing-the-game.md` says. A task about a model, an animation, sound, or light and effects also follows that command's skill: `${CLAUDE_PLUGIN_ROOT}/skills/model/SKILL.md`, `animate`, `audio` or `effects`.
4. **Test** every acceptance criterion by running the game as the adapter describes. Always check that the game starts, the console shows no errors from this work, and what worked before still works. Follow **Playtesting** in the adapter for what Play may touch.
5. Passed: save the place as the adapter describes. Only after the save succeeds, set `done` and write `Last task:` to `state.md`. If saving fails, stop the run and report it.

**Set a task aside** (`blocked`, with the reason) when it needs the user and no
consent covers it, when a matter of taste is open, or after two different attempts
failed. Leave the game working: undo a half-made change that breaks it, using what you
noted. If you cannot restore it, do not save; stop the run and say what
is left. Otherwise take the next task that does not depend on it.

In automatic mode, do not stop to ask. Proceed on independent tasks.

## 4. Checkpoints

After each milestone, and after each task if the mode says so: play through the
milestone's "Playable after it" as **Playtesting** in the adapter describes, compare screenshots with `forge/style.md`, then
write the test report.

- **Supervised:** tell the user how to try it, and wait. Their feedback becomes changes or new tasks before going on.
- **Automatic:** continue.

## 5. Finish

When no task can be taken, clear `Consents:`, write the run report, set `Stage: building`, or `done`
when every task is `done` or `dropped`, and give the user the short version: what
works, what waits for them, how to try it.

A run may be interrupted at any point. On the next start, a task left `doing` is
checked against the game first: finish it or redo it.
