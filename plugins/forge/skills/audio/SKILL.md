---
name: audio
description: "Add music and sound effects that fit the game's style: find them in the asset store or use the user's files. Use when the user wants sound, music, or says the game feels quiet or flat."
---

# Forge: audio

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/changing-the-game.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- **Connection**, **Restore point** and **Playtesting** in `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/audio.md`

## 1. Sound list

Read `style.md` and the design. List the moments that need sound, most frequent
first, with the mood of each. A few good sounds beat many.

## 2. Pick

For each, offer a few candidates with their names and lengths and let the user
listen and choose. You cannot hear: never claim a sound fits.

## 3. Add

Follow `changing-the-game.md`. One place controls volume, music is quieter than
effects, and the player can turn music off. Record each sound in
`forge/assets.md`: name, source, asset ID, creator.
