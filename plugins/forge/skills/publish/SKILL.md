---
name: publish
description: "Prepare a game for release: check it is ready, draft the name, description, icon, thumbnails and questionnaire answers, and give the user the steps. Use when the user wants to publish, release or launch the game."
---

# Forge: publish

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/publishing.md`
- **Connection** and **Playtesting** in `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`

**Forge never publishes.** The user presses every button that makes the game
public or uploads to their account, or approves that exact upload.

This command writes only in `forge/`. Without `forge/state.md`, ask whether this
folder is the game folder.

## 1. Ready?

Look in `forge/reports/` for a recent playtest and audit. Missing or with open
blockers: say so and recommend them first. The user decides.

Read the design and the game for what affects the rules: paid items, random
rewards, violence, chat, user-made content.

## 2. Draft

In `forge/release/`: two or three names and descriptions that say only what the
game has, icon and thumbnail pictures or a brief for them, and draft answers to
the content questionnaire with the fact behind each. The user checks and submits
the answers: they are responsible for them.

## 3. Checklist

Write `forge/release/checklist.md`: each requirement, done or waiting, and the
steps the user takes, in order. Record `Publish: prepared <date>` in `state.md`;
`Publish: done` only when the user says they published.
