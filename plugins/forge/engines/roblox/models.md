# Roblox: models

| Source | How |
|---|---|
| the user's own file | **File > Import** ([importer](https://create.roblox.com/docs/en-us/studio/importer.md)): `.fbx`, `.gltf`, `.glb`, `.obj`. Load the `rbx-import-asset` skill for doing it by upload |
| generated mesh | `generate_mesh`: organic or detailed. Set `size` and `maxTriangles`; name `partNames` for parts that will move |
| generated procedural model | `generate_procedural_model`: structures, blocky or repeated things with attributes. Prefer it to placing many parts by script |
| Blender | export, then import or upload |
| Creator Store | `search_asset`, then `insert_asset`. Search free assets unless the user asks for paid ones |

- One mesh holds at most 20,000 triangles ([specifications](https://create.roblox.com/docs/en-us/art/modeling/specifications.md)).
- Long generations: pass `async`, then `wait_job_finished`; it can return while the job is still running, so call it again.
- `generate_texture` replaces the model's look in place: duplicate the model first.
- **Store assets can carry scripts.** Insert into `ServerStorage` and read every script in it before moving it into the world or pressing Play. Tell the user in plain words what they do. Flag `require` with a number, `loadstring`, `getfenv`, web requests and hidden or unreadable code; recommend removing the script or the asset. In an automatic run, set the task aside.
- An asset owned by someone other than the game's owner needs the user's yes, naming both.

## Uploading

Needs the user's approval, naming each file. `open_cloud_invoke` with
`POST /assets/v1/assets` and the file; the creator is the game's owner (user or
group, see `context` from `search_asset`). Poll the operation for the asset ID.
Never ask for an API key; if a scope is missing, the user grants it in Studio.
