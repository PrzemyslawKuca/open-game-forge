---
name: analytics
description: Compare what real players do with what was planned or simulated, find where they leave or get stuck, and add event recording where it is missing. Use when the user has a published game and asks how players behave, retention, or why they leave.
---

# Forge: analytics

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/reports.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/analytics.md`

## 1. Is there data?

A game that is not published or has no players has none: say so and stop, or offer
to add event recording for later.

## 2. Get it

Do **Connection** from the adapter first and check the game is the one in
`state.md`, so the numbers are its own.

Read it as the adapter describes, or ask the user for numbers or screenshots from
their dashboard. Never invent or fill in a figure. Keep no data about individual
players in `forge/`.

## 3. Compare

Against `economy.json` and its report if they exist, and the targets in the
design. Say how many players and days each number covers; with few, say it may be
chance. Write `forge/reports/analytics-<YYYY-MM-DD>.md`: what differs, the likely
reason marked as a guess, and one change to try. Changing numbers is
`/forge:economy`'s job.

## Recording events

Adding it changes the game: follow `${CLAUDE_PLUGIN_ROOT}/core/changing-the-game.md`
and `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`. Propose the few events that
answer the user's question first.
