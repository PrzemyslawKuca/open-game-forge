---
name: economy
description: Analyse and balance a game economy by simulating many players, to find where they get too many or too few resources. Use when the user asks about balance, prices, rewards, progression speed, pacing or monetization numbers, or wants to simulate players.
---

# Forge: economy

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/core/reports.md`
- [model.md](model.md), the format of the simulation's input.

This command writes only in `forge/`. It does not change the game. Without
`forge/state.md`, ask whether this folder is the game folder before creating anything.

## The simulator

`${CLAUDE_PLUGIN_ROOT}/skills/economy/simulate.py` does all the arithmetic. It
runs on the user's computer, so 100 players cost no more conversation than one.
Never estimate results yourself.

It needs Python 3. Check with `python3 --version` (Windows: `python --version`).
If it is missing, help the user install it from <https://www.python.org/downloads/>.
Run each command on its own, exactly as written, from the game folder: a chained
command may be refused where the plain one is allowed.

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/economy/simulate.py" forge/economy.json --svg forge/reports/economy.svg
```

For proposed numbers, use the second file and a second chart, so the first survives:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/economy/simulate.py" forge/economy-proposed.json --svg forge/reports/economy-proposed.svg
```

On Windows the command is `python`.

## 1. Gather the numbers

If `forge/economy.json` exists, check with the user what changed and reuse it.
Otherwise build it from, in this order:

- **An existing game:** `forge/game-map.md`, then the scripts that hold prices and rewards, with read-only tools.
- **A new game:** `design.md`.
- **The user**, for what neither says.

Show the numbers in one table, each marked **from the game**, **from the design**
or **guess**. Done when the user has confirmed them.

## 2. Agree the targets

Propose targets that fit the genre, such as time to the first purchase, the longest
acceptable wait and when the content should run out, and say why. Get approval
before judging anything: without agreed targets there is no "too much".

Default to four profiles (casual, regular, grinder, paying) and 100 players.

## 3. Simulate and fix

1. Run the simulator on the current numbers.
2. Explain the findings in plain words: who is affected, how many, and why.
3. For each problem, change numbers in a copy, `forge/economy-proposed.json`, and run again. Repeat until the targets are met or you can say which targets conflict.

## 4. Report

Write `forge/reports/economy-<YYYY-MM-DD>.md` with the test report table, then:

- before and after for every profile, not only the ones that improved,
- the chart,
- the proposed changes as old → new values,
- what the model leaves out, and that simulated players buy by a simple rule, so this is a guide and not a forecast.

## 5. Apply

Ask which changes the user accepts. Move the accepted numbers to
`forge/economy.json` and into `design.md`.

The game itself is not changed here. List the exact script or object for each
value, and if there is a plan add a task the way
`${CLAUDE_PLUGIN_ROOT}/core/tasks.md` describes.
