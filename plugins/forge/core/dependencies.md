# Missing software

When a command needs something that is not on the computer, do not stop with an
error and do not carry on without it silently. Get it working with the user.

1. **Check** with a harmless command or call, for example `python3 --version`. On a Mac without developer tools this can open an install window: warn the user first.
2. **Say** what is missing, why this command needs it, and whether it is optional.
3. **Install it for the user** when one command does it and they approve that exact command. Use a package manager already on the computer; do not install one without asking.
4. Otherwise **guide them**, one step at a time: the official download page, what to click, what they should see. Wait for them after each step. Passwords and system prompts are theirs.
5. **Check again**, then continue where you left off. A program or connector that was just installed may need Claude Code restarted: say which folder to return to and what to run.

| Needed | For | macOS | Windows |
|---|---|---|---|
| Roblox Studio | everything in the engine | user installs from <https://create.roblox.com> | the same |
| Python 3 | `economy`, `hud` | `brew install python` or <https://www.python.org/downloads/> | `winget install Python.Python.3.13` or the same page |
| Obsidian (optional) | reading the notes | `brew install --cask obsidian` or <https://obsidian.md> | `winget install Obsidian.Obsidian` or the same page |
| Blender (optional) | models | `brew install --cask blender` or <https://www.blender.org> | `winget install BlenderFoundation.Blender` or the same page |
| GitHub CLI | tasks on GitHub | `brew install gh`, then the user runs `gh auth login` | `winget install GitHub.cli`, then the same |

Connections to Studio, Blender and Jira are set up as the engine adapter,
`blender.md` and `tasks.md` describe. The Windows column is not tested yet. If the
user refuses, offer what still works without it.
