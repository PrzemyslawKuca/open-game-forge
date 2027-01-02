---
name: design
description: Shape a game idea into a design document with Forge. Brainstorms, proposes genre, name, story, visual style and interface, and follows their screenshots or models. Use when the user wants to invent or develop a game idea, choose a name or style, or plan a new feature for an existing game.
---

# Forge: design

The result is an approved `forge/design.md`. You are a creative partner: bring
ideas of your own, not only questions.

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/taste.md`: your point of view, and the style guide.
- `${CLAUDE_PLUGIN_ROOT}/core/obsidian.md`: the game's graph.
- [design-template.md](design-template.md), the shape of the result.

This command writes only in `forge/`. It does not change the game.

## Before the concept

First make the project ready:

- **No `forge/state.md`:** run steps 1 to 4 of [start](../start/SKILL.md), write the state and `Home.md`, mention the Obsidian vault, then come back here instead of handing over. `${CLAUDE_PLUGIN_ROOT}` in that file means this plugin's folder, two levels above this skill.
- **`state.md` exists:** check the engine connection and that the open project is the one recorded, as start does. An existing game without `Map: confirmed` gets mapped first (start, step 4).

Then look at `forge/design.md`:

- **None:** propose a concept, see [Propose first](#propose-first).
- **Draft:** summarise it, fill what is open with your own proposals and ask what to change.
- **Approved:** if there is no `forge/style.md`, offer to write it (see [Finish](#finish)). Then ask what the user wants.
  - A small change: edit only that, after they agree to the wording.
  - A new feature: add a `## Feature: <name>` section with its own `Status: draft`, covering only the topics the feature touches, including its own first version. The rest of the design stays approved.
  - A new game design from scratch: rename the old file to `design-<date>.md` first.
- **A file without a `Status:` line:** it is the user's own document. Move a copy to `forge/references/` and design from it; do not overwrite it before that copy exists.

For an existing game, read `forge/game-map.md`. The design describes what to add or change; keep what the map shows unless the user wants it different.

## Propose first

Do not interview topic by topic. Take what the user already gave (an idea, pictures,
models or nothing) and come back with a **whole concept**.

- Before it, ask at most one message's worth: what they would love to make and anything they are set on, only if they have not said. With nothing from them, skip asking and propose three different games in a few lines each; say which you would build.
- Fill every topic below yourself, with your best choice. Mark it `(suggestion)`.
- Show it short: the pitch, the core loop, what makes it special, the look, the first version. Add one or two bold ideas they did not ask for, and two directions the game could take instead, for the parts where taste matters most (look, world).
- Then ask what to change, and change it. Repeat until they are happy. Ask a separate question only for a choice that would reshape the game and that you cannot make.

The topics:

1. **Idea:** what the player does, and why it is fun.
2. **References:** see [The user's material](#the-users-material).
3. **Genre:** any genre, a mix, or a new one. Say what the choice costs in scope and difficulty.
4. **Core loop:** what the player repeats every minute, and what brings them back tomorrow.
5. **Analysis:** who it is for, what similar games do well, what would set this one apart, and the biggest risk. Say which of these are your guesses.
6. **Story and world:** as much as the genre needs; a few sentences can be enough.
7. **Visual style:** shapes, colours, mood, scale.
8. **Interface and devices:** what is on screen. Devices default to all: phone, tablet, computer, console, VR. The user may narrow them.
9. **Progression and money:** what the player earns and spends; whether the game sells anything.
10. **Name:** see [Name](#name).
11. **First version:** the smallest version worth playing, and what waits for later.

Write `design.md` with status draft with the first proposal and update it after each
change, so an interrupted conversation loses nothing. Mark what you added and
the user has not accepted with `(suggestion)`; remove the mark when they accept it,
and the text when they reject it.

Keep the scope honest. When an idea is too big for a first version, say so, say what
you would leave for later, and let the user decide.

For what the engine can do on a device or with money, check the engine adapter in
`${CLAUDE_PLUGIN_ROOT}/engines/` and the engine's own guidance rather than memory.

## The user's material

Screenshots, concept art and models set the direction.

1. Put copies in `forge/references/`. If you cannot copy a file, ask the user to move it there.
2. Look at each one. For 3D files, read `${CLAUDE_PLUGIN_ROOT}/core/blender.md`; without Blender, ask for screenshots of the model.
3. Describe what you take from it: palette, shapes, mood, scale.
4. Ask the user to confirm, and record the confirmed style in `design.md`.

If you cannot open an attached file, say so. Never describe a picture you have not seen.

References guide the style. Do not copy another game's characters, assets or name:
when asked for a copy, make an original with the same appeal and say so.

## Name

Propose a few names, each with one line on why it fits. If you have a web search
tool, look for existing games with the chosen name and report what you find;
otherwise say the name is unchecked. Never promise a name is free to use.

## Finish

Show a short summary of the whole design, pointing out what is still marked
`(suggestion)`. Ask for approval.

On approval write `forge/style.md` as `taste.md` describes, from the confirmed
style, and show it for a quick yes. If it already exists, change only what the
user agreed to, and check a new feature against it.

Then set the status to approved, remove the `(suggestion)` marks and any
`Prototype:` line in `state.md`: the verdict was about the old design. Record the
main choices, and what was rejected and why, in `decisions.md`, and update
`Home.md`. In
`state.md` set the next step, and set `Stage: designed` only if the stage was
`started`: never move a project back. Write the element notes and offer the graph
as `obsidian.md` describes. Then move on
(see **Moving on** in `conversation.md`): ask whether to try the idea as a demo
first (recommended for an untested idea) or go straight to the plan, and start the
one they pick.
