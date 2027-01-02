---
name: effects
description: "Light, atmosphere, particles and other visual effects in the game's agreed style, checked for phones. Use when the user wants VFX, lighting, shaders, glow, weather, mood, or says the game looks flat."
---

# Forge: effects

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/changing-the-game.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`
- **Connection**, **Restore point** and **Playtesting** in `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/effects.md`

## 1. Effect list

Read `style.md` and the design, and look at the game (screenshots). Without being
asked, propose:

1. **The mood:** time of day, light, atmosphere, colour grade. Do this first; everything else is judged under it.
2. **Moments:** what the player does or earns that should be felt, most frequent first. A small effect for the frequent, a big one for the rare.
3. **Places:** what in the world should glow, move or drift.

Keep it short and say what you would leave out. Effects guide the eye: where
everything shines, nothing does.

## 2. Build

Follow `changing-the-game.md`. Change the mood, take before and after screenshots
from the same camera, and show them. Keep the old values so it can be undone. Then
the moments and places, each in its own named module or folder.

## 3. Check

Play each effect and look at it. Check the game stays readable, the interface is
not washed out, and it holds on a phone. You judge stills; movement is the user's
call, so say what to watch for. Record what was added in `forge/assets.md` and the
mood values in `style.md` under `## Light and mood`.
