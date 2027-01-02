---
name: localize
description: Translate a game's text into other languages with a table the engine can load, and check the interface still fits. Use when the user wants translations, more languages or players from other countries.
---

# Forge: localize

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/changing-the-game.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- **Connection**, **Restore point** and **Playtesting** in `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/localization.md`

## 1. Collect

Ask which languages. Find every text the player reads: interface, prompts,
messages from scripts. Text built by joining pieces needs a placeholder entry
instead; list those as changes to the game.

An existing game may already have a table. Ask the user to download it first and
put it in `forge/`; never guess that there is none.

## 2. Translate

Start from the downloaded table and add only what is missing: keep every existing
row and translation unless the user asks to change it. Write `forge/localization.csv` in the adapter's format. Keep names, placeholders
and the voice from `style.md`; give `Context` where a word is ambiguous.

Say plainly that these translations have not been reviewed by a native speaker.

## 3. Put it in

The user uploads the table as the adapter describes. Code changes follow
`changing-the-game.md`. Then check the longest language on a small screen; if
`forge/hud.json` exists, try the longer labels in a copy of it with
`${CLAUDE_PLUGIN_ROOT}/skills/hud/mockup.py`.
