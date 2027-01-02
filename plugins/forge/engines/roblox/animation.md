# Roblox: animation

In this order:

1. **Code** (`TweenService`) for doors, pickups and interface. Nothing to upload.
2. **Animation graphs** and clips for characters and creatures. Call `get_best_practices` with "animation" first: it covers graphs, and R15 avatars now using `AnimationConstraint` joints.
3. **Clips from the Animation Editor** (Avatar tab), [editor guide](https://create.roblox.com/docs/en-us/animation/editor.md).
4. **Video to animation:** `generate_animation_from_video` uploads the video to Roblox (approval needed) and returns a `KeyframeSequence`.

- A clip plays in a game only once published: **⋯ > Publish to Roblox** in the editor, choosing the group as creator for a group game. The user does this. Saving only keeps a copy in the place.
- Play it by loading an `Animation` with its `rbxassetid://` on an `Animator` ([using animations](https://create.roblox.com/docs/en-us/animation/using.md)). Non-character rigs need an `AnimationController` with an `Animator`.
- Uploading through Open Cloud takes `.rbxm` or `.rbxmx` (see [models.md](models.md), Uploading).
- Who may play another creator's animation is not verified here: use the game owner's own.
