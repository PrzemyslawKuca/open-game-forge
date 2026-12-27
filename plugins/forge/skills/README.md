# Skills

One folder per command: `skills/<command>/SKILL.md`, called as `/forge:<command>`.
The command list and stages are in [docs/spec.md](https://github.com/PrzemyslawKuca/open-game-forge/blob/main/docs/spec.md).

A skill holds the **workflow**, which is the same for every engine:

- Shared rules live in `../core/`.
- Anything engine-specific lives in `../engines/<engine>/`.

Skills refer to both through `${CLAUDE_PLUGIN_ROOT}`, for example
`${CLAUDE_PLUGIN_ROOT}/engines/roblox/README.md`.

Do not add a folder before its skill works: an empty `SKILL.md` would register a broken command.
