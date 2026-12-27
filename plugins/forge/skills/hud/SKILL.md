---
name: hud
description: Design a game's on-screen interface for phones, tablets, computers and consoles, with mockups to compare and checks for overlaps and unreachable buttons. Use when the user wants a HUD, menus, buttons, screen layouts, or says the interface is cluttered or broken on some device.
---

# Forge: hud

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- [layout.md](layout.md), the format of a layout.
- **Interface and devices** in `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`.

This command writes only in `forge/`. It does not change the game. Without
`forge/state.md`, ask whether this folder is the game folder before creating anything.

## 1. What the screen must do

Read `design.md` and `style.md`; for an existing game, `game-map.md` and the
current interface with read-only tools. Without any of these, ask what the player
does and needs to see.

Devices default to those in the design, otherwise all. List every screen and, for
each, what the player **must** see or press. The single most important thing on
each screen is named. Done when the user agrees with the list: cut, do not add.

## 2. Mockups

Write `forge/hud.json`, following `style.md` including its text colours, then draw and check it. It needs
Python 3 (`python` on Windows); if it is missing, help the user install it.

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/hud/mockup.py" forge/hud.json --out forge/reports/hud
```

Run it on its own, exactly as written, from the game folder. A different command
being denied earlier says nothing about this one: still try it. Fix findings and run again. A finding you
keep needs a reason the user hears.

When the layout is open (a new game, or the user dislikes theirs), offer two
arrangements that really differ and say which you would choose. Then ask the user
to open `forge/reports/hud/index.html` and react.

The checks use approximate screen sizes and reserved areas. Say so: a mockup is
not a test on a device.

## 3. Hand over

Once approved, leave one arrangement per screen in `hud.json`: remove the rejected
ones, give the chosen one the plain screen name and draw again with an empty
`forge/reports/hud`. Then write `forge/hud.md`: screens, what each shows,
behaviour on each input type, feedback on press, and which menus hide the movement
controls. If there is a plan, add tasks the way
`${CLAUDE_PLUGIN_ROOT}/core/tasks.md` describes, with the criterion "matches
`forge/hud.json` in Studio's device emulator". Building is the job of
`/forge:build`; if it is not available, say so.
