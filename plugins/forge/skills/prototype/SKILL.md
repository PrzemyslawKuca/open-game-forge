---
name: prototype
description: Check whether a game idea is fun before building it, with an honest assessment on paper, a small playable demo and a verdict. Use when the user wants to try an idea, make a demo or prototype, or asks if a game or feature makes sense.
---

# Forge: prototype

A cheap answer to one question: is this worth building? Spend as little as the
question needs.

Read these first:

- `${CLAUDE_PLUGIN_ROOT}/core/conversation.md`
- `${CLAUDE_PLUGIN_ROOT}/core/safety.md`
- `${CLAUDE_PLUGIN_ROOT}/core/project-files.md`
- `${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`

## Before

Without `forge/state.md`, ask whether this folder is the game folder before
creating anything.

Read `forge/design.md`. Without a design, ask the user for three things: what the
player does, what repeats, and why they would come back. A full design is not
required; suggest `/forge:design` for later.

## 1. Paper check

No building. In at most one screen, say:

- whether the core loop is clear,
- why a player would return,
- what similar games suggest (mark guesses as guesses),
- the one thing most likely to fail.

Give a plain opinion, including "this is weak" when it is. Then ask whether to
build a demo, change the idea first, or stop.

## 2. Agree the scope

Propose the demo and get approval before building:

- **The question it answers**, for example "is racing the sunset tense or annoying?"
- **In:** the core loop only, one level or round, simple parts, the least interface needed to play.
- **Out:** final art, story, saved data, shop, monetization, menus.

One question per demo. If the scope needs more than a few scripts, cut it.

## 3. Build in an empty place

Never build the demo inside an existing game. Open an empty place yourself, as **Demo place** in the engine
adapter and continue only when the place passes its check.

Build within the agreed scope, following **Building** in the adapter. Anything
outside the scope needs a new agreement.

## 4. Smoke test

Follow **Running** in the adapter. Done when the game starts, the console shows no
errors from the demo, and the core loop can be completed once. After two failed
attempts at the same problem, tell the user what is broken and ask how to go on.

Report what you verified and what you could not (for example, how it feels on a phone).

## 5. Verdict

Ask the user to play it, then ask about their experience one question at a time:
did they understand what to do, what was the best moment, what was annoying, did
they want to try again. Suggest letting one other person play without explanations.

Recommend **continue**, **change** (say what) or **drop**, based on their answers.
Your own test shows whether it works, never whether it is fun.

Write `forge/reports/prototype.md`: question, scope, what was built, what was
verified, the user's answers, verdict. Add `Prototype: <verdict>` to `state.md`
if it exists. On "change", offer to update the design with `/forge:design`, and remove
`Prototype:` from `state.md` once the design has changed.
On "continue", go on to the plan (`forge:plan`); on "change", to the design.
