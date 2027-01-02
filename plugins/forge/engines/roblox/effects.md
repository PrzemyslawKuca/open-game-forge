# Roblox: light and effects

Check each class in the API reference before relying on a property.

| Want | Use |
|---|---|
| mood | `Lighting` (`LightingStyle` Realistic or Soft, `ClockTime`, `Brightness`, ambients), `Atmosphere`, `Sky`, `Clouds` ([lighting](https://create.roblox.com/docs/en-us/environment/lighting.md)) |
| colour and camera | `BloomEffect`, `ColorCorrectionEffect`, `ColorGradingEffect`, `DepthOfFieldEffect`, `SunRaysEffect`, `BlurEffect`. In `Lighting` for everyone, in the `Camera` from a LocalScript for one player ([post-processing](https://create.roblox.com/docs/en-us/environment/post-processing-effects.md)) |
| sparks, smoke, rain | `ParticleEmitter`; `Emit()` for a one-off burst ([particles](https://create.roblox.com/docs/en-us/effects/particle-emitters.md)) |
| lasers, streaks | `Beam`, `Trail` |
| lamps | `PointLight`, `SpotLight`, `SurfaceLight` |
| outline on a target | `Highlight`; only 255 show at once, the rest are silently ignored |
| surfaces | materials, `Neon`, `SurfaceAppearance`, moving `Texture` offsets |

**Shaders:** the documentation offers no custom shader code. Say so when asked,
and build the look from the above. `EditableImage` and `EditableMesh` can animate
pixels and vertices from scripts, but have tight memory budgets on clients: use
them only when nothing else will do.

**Performance:** phones allow far fewer particles than computers, and shadow-casting
lights cost. Play effects on the client, burst instead of emitting forever, clean
up what you create, and keep `Shadows` to the few lights that need it.

**Comfort:** no fast flashing; skip camera shake and strong motion when
`GuiService.ReducedMotionEnabled` is on.

Skies and textures from the asset store need the same care as models, and uploads
need approval: see [models.md](models.md).
