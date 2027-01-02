# Contributing

Thank you for helping. The project is in early development, so feedback on the
[specification](docs/spec.md) is especially useful.

## Before a pull request

- For anything larger than a small fix, open an issue first.
- Keep one topic per pull request.
- If you touched the plugin, validate it:

  ```bash
  claude plugin validate . && claude plugin validate plugins/forge
  ```

- If you touched a Python script, run the tests:

  ```bash
  python3 -m unittest discover -s tests
  ```

## Writing skills

- Workflow goes in `skills/`, shared rules in `core/`, engine details in `engines/`, scripts shared by commands in `tools/`.
- Write instructions in English. The skill itself talks to the user in their language.
- Keep `SKILL.md` short and move long material to separate files.
- Add a command only when it works. Try it on a real game first.

## Writing documentation

- Plain language, short sentences.
- Describe what exists as existing and what is planned as planned.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/), in English, one logical change each:

```
feat(forge): add the design interview
fix(roblox): save the place before building
docs: explain the automatic mode
```
