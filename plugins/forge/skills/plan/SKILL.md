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

Planning reads `forge/` and writes tasks. It needs no engine connection and does
not change the game.

## 1. Check what to plan

Read `state.md`, `design.md`, and for an existing game `game-map.md`.

- **No design, or `Status: draft`:** send the user to `/forge:design` and stop.
- **Existing game without a confirmed map:** send them to `/forge:start` and stop.
- **Approved feature section, tasks already exist:** plan only that feature, numbering on from the last task.
- **Plan already exists, nothing new:** show progress and ask what to change. Never rewrite or delete tasks that are doing or done.

If the design has open questions that change what gets built, settle them now, one
at a time, and record the answers in the design.

## 2. Ask

One at a time, each with a recommendation:

1. **Tracker:** local files (recommended for a beginner), GitHub or Jira. Check its connection as `tasks.md` describes.
2. **Mode:** supervised (recommended for the first milestone) or automatic.

## 3. Draft

Write milestones and tasks as `tasks.md` describes, from the design's first
version only; "Later" stays out. For an existing game, fit tasks to the systems in
the map and start with a task that makes the restore point.

Show a summary: each milestone, what the user will be able to play after it, and
its tasks by title. Point out every task that needs the user. Ask for approval.

Done when every item in the design's first version is covered by a task and the
user approves.

## 4. Save

Create the tasks in the tracker. In `state.md` set `Tracker`, `Mode`,
`Stage: planned` (only if it was `started` or `designed`) and the next step.

Building (`/forge:build`) is not available in this version: say so plainly.
