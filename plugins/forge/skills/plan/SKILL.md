---
name: plan
description: Turn an approved game design into milestones and tasks, tracked in local files, GitHub or Jira, and choose supervised or automatic building. Use when the user wants to plan the work, split a game or feature into tasks, or set up task tracking.
---

# Forge: plan

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/tasks.md`
- `${CLAUDE_PLUGIN_ROOT}/core/modes.md`
- `${CLAUDE_PLUGIN_ROOT}/core/obsidian.md`

Planning reads `forge/` and writes tasks. It needs no engine connection and does
not change the game.

## 1. Check what to plan

Read `state.md`, `design.md`, `plan.md` if it exists, and for an existing game
`game-map.md`.

- **No `state.md`:** do `forge:start` first, then come back.
- **No design, or its main `Status:` is draft:** do `forge:design` first, then come back.
- **Existing game without `Map: confirmed`:** do `forge:start` first, then come back.

What needs planning is every approved part that `plan.md` does not cover: `base`
(the design's "First version") and each approved `## Feature:` section (its own
first version). Draft features are left out; say so.

- **No `plan.md`:** plan all of it.
- **Something uncovered:** plan only that, numbering on from the last task, in new milestones.
- **The design changed inside a covered part** (the user edited it): compare it with the tasks and plan what is missing.
- **Nothing uncovered:** show progress and ask what to change. Never rewrite or delete tasks that are `doing` or `done`. Tasks the design no longer wants become `dropped`, after the user agrees.

If the design has open questions that change what gets built, settle them now, one
at a time, and record the answers in the design.

## 2. Tracker and mode

Do not ask up front. Unless `state.md` or the user says otherwise, take local files
and supervised mode, stopping after each milestone. State both when you show the
plan, with the alternatives in one line (GitHub or Jira; automatic), so one answer
approves everything.

Change the tracker only when the user asks: move the unfinished tasks, keep their
numbers, and update `plan.md`.

## 3. Draft

Write milestones and tasks as `tasks.md` describes. Include the look without being
asked: light and mood in the first milestone, and effects for the moments a player
should feel. A task that makes something the
player sees or reads has the criterion "matches `forge/style.md`", when that file
exists. "Later" stays out. For an
existing game, fit tasks to the systems in the map and start with a task that
makes the restore point.

Show a summary: each milestone, what the user will be able to play after it, and
its tasks by title. Point out every task that needs the user. Ask for approval.

Done when every item in what you are planning is covered by a task and the user
approves.

## 4. Save

Write `plan.md` and the tasks in the tracker. Link each task to the element notes
it builds, and offer the graph as `obsidian.md` describes. In `state.md` set `Tracker`, `Mode`,
the next step, and `Stage: planned` (also when new tasks reopen a `done` project;
leave `building` as it is).

Then ask whether to start building now, and on yes do it (`forge:build`).
