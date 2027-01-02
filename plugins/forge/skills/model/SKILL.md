---
name: model
description: "Make, import or find 3D models and bring them into the game in its agreed style: from the user's files, engine generators, Blender or the asset store. Use when the user wants a model, character, prop, building or pet, or wants their own model added."
---

# Forge: model

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/changing-the-game.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- **Connection**, **Restore point** and **Playtesting** in `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/models.md`
- `${CLAUDE_PLUGIN_ROOT}/core/blender.md` when Blender or the user's 3D files are involved

## 1. What and from where

Read `style.md` and the part of the design that needs the model. Agree what it is,
its size next to a character, what moves, and the source. The user's own files
come first; otherwise recommend one source and say why.

## 2. Make one, then the rest

Do **Before the first change** in `changing-the-game.md` first: placing a model
already changes the game.

Make one model, put it beside what exists, and show a screenshot against the style
guide: shapes, colours, scale. Get the user's yes before making a set. In an
automatic run, do not save an unapproved look into the game: remove it, keep the
screenshot and propose it in the report.

## 3. Bring it in

Follow `changing-the-game.md`. Give it a clear name and folder, anchor what should
not fall, set collisions to match the shape, and check the size on a phone-sized
view if it is something to tap.

Record each model in `forge/assets.md`: name, source, asset ID, creator, price,
approval.
