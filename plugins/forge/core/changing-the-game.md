# Changing the game

Read before any command changes the game. `safety.md` still applies.

## Before the first change of a session

1. The open game is the one in `state.md` `Project:`. If it differs or you cannot tell, ask and change nothing until the user says which is the game. Without `state.md`, send the user to `/forge:start`.
2. An existing game needs `Map: confirmed`; otherwise `/forge:start` first.
3. Make the restore point as the engine adapter describes, while the user is present.
4. Before the first Play, settle saved data as the adapter's playtesting rules say. While Play can write live data, test nothing that saves, and tell the user.

## While changing

- Before editing a script, save its current source under `forge/reports/undo/<task or date>-<n>/`, and note every object you add or change. Replace nothing without keeping the original, and never overwrite an earlier copy: it holds the true original.
- Change only while the game is not running.
- Stay inside what was asked; note other problems as proposals.

## After

- Test by running the game: it starts, the console shows no errors from this work, what worked before still works, and the new thing does its job.
- Save the game as the adapter describes. Only after the save succeeds is the work done. If saving fails, stop and say so.
- If the change cannot be made to work, restore what you noted. If you cannot, do not save; stop and say what is left.
