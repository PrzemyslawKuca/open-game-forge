# Engines

One folder per engine. Skills stay engine-independent and read the adapter of the
detected engine.

| Engine | Status |
|---|---|
| [roblox](roblox/) | first target, partly written |
| [unity](unity/) | planned |
| [unreal](unreal/) | planned |

## What an adapter must describe

1. **Detection:** how to recognise a project of this engine.
2. **Connection:** required tools, how to check them, how to set them up.
3. **Reading a project:** how to build the game map.
4. **Building:** where code and content live, and how to change them.
5. **Running and playtesting:** how to start the game, send input and capture results.
6. **Devices and UI:** supported targets and how to test them.
7. **Models:** how to import from Blender.
8. **Safe copy and publishing:** how to back up a project, and which actions publish it or cost money.
9. **Audit:** engine-specific security, data and performance checks.
10. **Release:** store assets and rules, analytics, translations and audio.

Start with one file, `README.md`, and split it when it grows.

## Adding an engine

Also update the engine tables here and in the repository README.


Add its folder here. If a skill needs changes to support it, the engine detail
probably leaked into the skill and should move into the adapters.
