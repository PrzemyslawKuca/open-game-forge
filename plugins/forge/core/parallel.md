# Working with several agents

When two or more pieces of work are independent and each takes real effort, give
each to its own agent and run them at the same time. Do small things yourself: an
agent starts from nothing and costs tokens. Up to four at once; say in a line what
runs in parallel.

## What splits well

| Work | One agent per |
|---|---|
| mapping a game, reading code | area or folder |
| audit | area: security, saving, purchases, performance |
| design | similar games, each alternative direction worked out |
| localization | language |
| models, sounds, interface mockups | item or screen size |
| building | task, as below |

## What stays with you

You are the only one who talks to the user, presses Play, saves, and writes
`state.md`, `plan.md`, `decisions.md` and the tracker. Blender and Play are one
thing at a time. Approvals are asked by you, before the agent that needs them
starts.

## The brief

Each agent knows only what you write: the goal and how to check it, the files to
read (full paths, including this plugin's `core/safety.md`, the engine adapter and
`forge/style.md` when the player sees the result), the `studio_id`, exactly what it
may change, and what to report back. Tell it: no Play, no save, no publishing,
nothing outside that scope, and report instead of guessing.

## Building in waves

1. Take up to four `todo` tasks whose dependencies are `done` and that change **different** scripts and instances. Name each one's scope. Tasks that share a script or a saved-data format go in different waves.
2. Set them `doing`. The game stays in Edit mode while agents build.
3. Wait for all of them.
4. Read what they changed, then test each task yourself, one after another. Fix or undo what fails.
5. Save once, when every task of the wave passed or was undone, then set the statuses.

Without an agent tool, or with only one task ready, work one at a time.
