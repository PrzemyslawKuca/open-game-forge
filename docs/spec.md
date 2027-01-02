# Forge: specification

Status: **draft**. All commands for Roblox are written. `start`, `design`, `plan`, `economy` and `hud` have been tried on sample projects; none has changed a real game yet.

Forge is a Claude Code plugin that guides a person from an idea to a playable game, and improves games that already exist. Roblox comes first; Unity and Unreal are planned (see [Engines](#10-engines)).

## 1. Principles

- **For beginners first.** Plain language, one question at a time, each with a recommended answer. Experienced users can accept the recommendations quickly or call single commands.
- **One main command, many focused ones.** `/forge:start` leads the user through everything. Every other command also works on its own, for example only to make models.
- **New and existing games.** Every command supports both.
- **Self-contained.** No dependency on third-party or personal skill packs. It may use what the engine's own tools serve, such as the skills and best practices of the Roblox Studio MCP.
- **Language.** Skill instructions are written in English. The conversation and the game documents default to English and switch to the user's language when they write in another one.

## 2. Requirements

| Tool | Needed for |
|---|---|
| Claude Code | everything |
| The engine's editor with its MCP (Roblox: Roblox Studio) | everything |
| Blender with its MCP | optional: one way to make models, and reading supplied 3D files |
| Jira or GitHub | only if chosen for task tracking |
| Python 3 | the economy simulation, HUD mockups and the game graph |

Each command checks the software and connections it needs before it starts. Missing software is installed with the user's approval, or the user is guided through it. Checks use light calls.

### Where models come from

The user chooses, per game or per model:

- **The user's own** models and assets. They come first when provided.
- **Engine generators** (Roblox: mesh and procedural model generation in Studio). Nothing extra to install.
- **Blender**, for more control over the result.
- **Ready-made assets** from the engine's store. Forge names the source and asks before inserting something another creator owns.

A game can also be built from simple parts only.

## 3. Commands

| Command | What it does | Main output | Stage |
|---|---|---|---|
| `/forge:start` | Detects where the project is and leads to the next step | project state | 1 |
| `/forge:design` | Proposes a concept, analyses and brainstorms | game design document | 1 |
| `/forge:prototype` | Builds a small playable demo to check whether the idea is fun | demo and a verdict | 1 |
| `/forge:plan` | Splits the design into milestones and tasks | tasks in the chosen tracker | 1 |
| `/forge:build` | Works through the tasks | the game, progress notes | 1 |
| `/forge:playtest` | Plays the game as a player would; looks for blockers, errors and obvious imbalances | test report | 2 |
| `/forge:economy` | Simulates players and analyses the economy | charts, proposed numbers | 2 |
| `/forge:hud` | Designs the interface for the chosen devices | HUD design (built by `/forge:build`) | 2 |
| `/forge:model` | Makes or imports models from the chosen source and brings them into the engine | models | 3 |
| `/forge:animate` | Animates characters, objects and interface in the confirmed style | animations | 3 |
| `/forge:effects` | Light, atmosphere, particles and other effects in the confirmed style | effects | 3 |
| `/forge:audit` | Security, data saving, mobile performance | audit report | 3 |
| `/forge:publish` | Prepares the release: icon, thumbnails, description, age questionnaire, rules for paid random items | release checklist and assets | 3 |
| `/forge:analytics` | Compares real player data with the simulation | report | 3 |
| `/forge:localize` | Translates the game | translations | 3 |
| `/forge:audio` | Music and sound effects | audio | 3 |


## 4. Flow for a new game

1. **Connection check.**
2. **Design** (`design`): concept, then analysis, story and visual style, target devices, then brainstorming with proposed solutions. Devices default to all (phone, tablet, computer, console, VR); the user can narrow them.
3. **Prototype** (`prototype`, optional but recommended): check the idea before investing in it.
4. **Plan** (`plan`): the user chooses the tracker and the mode.
5. **Build** (`build`): milestone by milestone, testing after each one.
6. **Test and balance** (`playtest`, `economy`).

### Prototype

A cheap answer to "does this make sense, and is it fun?" before the full build.

1. **Paper check:** an honest assessment of the design: is the loop clear, why would someone return, what similar games suggest, what is most likely to fail. Nothing is built.
2. **Demo:** only the core loop, from simple parts. No final art, story, saving or shop. It is built in an empty place, never inside an existing game.
3. **Verdict:** the user plays it and answers a few questions. Forge recommends: continue, change (with a proposal) or drop.

The scope is agreed before building, to keep token use low. Forge can find broken or confusing parts, but whether the game is fun is judged by people playing it.

### Animation

`/forge:animate` uses what the engine already has, in this order of effort:

- **Code tweens** for objects and interface (doors, pickups, buttons).
- **Rig animations** for characters and creatures: ready-made ones, the engine's animation tools (Roblox: animation graphs), or Blender.
- **Video to animation**, where the engine offers it (Roblox Studio does).

Uploading anything, including a source video, needs the user's approval.

No separate web renderer such as three.js: it cannot run inside Roblox, so its results would have to be rebuilt in the engine.

### Creative partner

`/forge:design` does more than collect answers. It takes the initiative: it proposes a whole concept first and asks only what it cannot choose itself.

- **Starting from anything:** a full concept, a vague idea, a few reference images, or nothing at all.
- **Genre:** helps choose one. It is not limited to a fixed list: it can mix genres or propose an unusual one, and says what each choice means for scope and difficulty.
- **Name:** proposes several names with a short reason for each. It checks for existing games with the same name where it can, without promising that a name is free to use.
- **Design:** proposes distinct directions (visual style, characters, world, interface) so the user can compare them and combine parts.
- **The user's material:** screenshots, concept art and 3D models set the direction (reading 3D files needs Blender; without it, screenshots of the models work). Forge describes what it reads from them (palette, shapes, mood, scale), asks the user to confirm, and keeps new content consistent with it. `/forge:model` and `/forge:hud` follow the same confirmed style.

Forge has its own taste and says what it would choose, but the user's preference wins. The confirmed style becomes `forge/style.md`, which commands read before making anything the player sees, so the game stays consistent.

References guide the style. Forge does not copy another game's characters, assets or name.

The agreed style is summarised in `design.md` and detailed in `style.md`, and the user's files are kept in `forge/references/`.

## 5. Existing games

Before changing anything, Forge:

1. reads the place,
2. writes a short **game map** (systems, scripts, economy) and asks the user to confirm it,
3. makes a restore point before the first change (not while only reading), asking the user when Forge cannot,
4. follows the existing structure and code style in what it adds.

This is part of stage 1. `/forge:start` does it, and any command run on its own does it first if there is no game map yet.

## 6. Tasks and project files

The user chooses where tasks are tracked: **Jira**, **GitHub** or **local Markdown files**.

Every task has: goal, acceptance criteria, dependencies, status and milestone.

Whatever the tracker, Forge keeps a local state file so that an interrupted run can resume.

Files live in the **game's** folder, not in the Forge repository. The `forge/` folder is an Obsidian vault: linked Markdown notes the user can read and edit, with a start page and a log of agreed assumptions. Obsidian is optional.

```
<game-folder>/forge/
  Home.md        start page
  decisions.md   agreed assumptions, with date and reason
  design.md      game design document
  style.md       style guide
  references/    screenshots, art and models from the user
  game-map.md    existing games only
  state.md       current stage, mode, last finished task
  economy.json   economy model
  tasks/         local tracker only
  reports/       test, economy, audit and morning reports
```

In Roblox, game code lives in Studio and is edited through the MCP. As a result, the code has no git history.

## 7. Modes

The user chooses one:

- **Supervised:** Forge stops for acceptance after each milestone, or after each task if the user prefers.
- **Automatic:** Forge continues across milestones without stopping, for example overnight, so the game can be tested in Studio in the morning.

In automatic mode:

- A blocked task, or one that needs the user's taste, is set aside with a note. Work continues on independent tasks.
- Bugs and blockers are fixed automatically.
- Balance and visual changes are only proposed, and listed in the morning report.

### Never without asking, in any mode

- Publish the game. **Automatic mode never publishes.**
- Spend money or create paid items (Roblox: Robux).
- Upload assets to the user's account.
- Delete existing objects.

### Preflight checklist (before an unattended run)

- Studio (and Blender, if needed) connected.
- Permissions granted, so the run does not stop on a prompt.
- Computer will not go to sleep.
- Restore point made.
- One-time consents for the whole run, such as asset upload. Without consent, the task that needs it is set aside.

State is saved after every task. After an interruption (disconnect, usage limit, restart) the run resumes where it stopped.

### Morning report

What was done, what was set aside and why, proposals awaiting a decision, and how to test the result.

## 8. Testing

Every test ends with a **short report** in one format:

| Result | Evidence | Problem | Proposed fix |
|---|---|---|---|

- **Playtest** runs after each milestone and on demand. Forge starts the game, moves the character, uses the interface and takes screenshots. It also checks the first five minutes: does a new player know what to do and get a reward quickly?
- **Economy:** finds where players get too many or too few resources. Forge proposes targets for the genre (for example time to first upgrade), the user approves them, and a simulation compares them with a crowd of players of several types: casual, regular, grinder, paying. It is a program, not the model's estimate, so its cost does not grow with the number of players. Changes are applied only after acceptance. Until building is released, `economy` updates the numbers in `forge/` and lists what to change in the game.
- **Audit:** exploitable server calls, loss of saved progress, performance on weak phones.

**Limit:** a live playtest cannot play through many hours of progression or judge whether the game is fun. Live play finds blockers, errors and obvious imbalances; simulation finds long-term ones.

## 9. Stages

| Stage | Scope | Done when |
|---|---|---|
| 1 | `start`, `design`, `prototype`, `plan`, `build` with a basic smoke test (the game starts, no errors, the new feature works), existing-game map, both modes | A new small test game (a simple collecting simulator) goes from idea to playable, including one unattended run |
| 2 | `playtest`, `economy`, `hud` | The test game gets reports with proposed fixes, and its HUD works on the chosen devices |
| 3 | `model`, `animate`, `audit`, `publish`, `analytics`, `localize`, `audio`, `effects` | Each command completes its task on the test game |

Each stage is also tried on a **copy** of an existing game.

Out of scope for now: Rojo, Unity and Unreal implementations, other 3D tools.

## 10. Engines

The same commands work for every engine.

| Part | Holds | Location |
|---|---|---|
| Skills | the workflow of each command | `plugins/forge/skills/` |
| Core | shared rules: modes, consents, tasks, reports | `plugins/forge/core/` |
| Engine adapters | tools, APIs and checks of one engine | `plugins/forge/engines/<engine>/` |

`/forge:start` detects the engine of an existing project, or asks for a new one. While only Roblox is implemented, it does not offer the others.

Where this specification names Studio, places or Robux, it describes the Roblox adapter. The general rules (for example: never publish without asking) apply to every engine.

## 11. Verification

### Checked on 2026-12-27 (documentation and tool descriptions, not yet tried in a run)

**Unattended run**

- The run uses an interactive Claude Code session in **auto** permission mode, kept going by `/goal` with a completion condition and a turn or time bound. ([goal](https://code.claude.com/docs/en/goal), [permission modes](https://code.claude.com/docs/en/permission-modes))
- Auto mode cannot be turned on from a project's settings files, and no documentation found says a plugin can turn it on. So the preflight checklist asks the user to switch it on and to start the goal.
- Auto mode can still stop: explicit ask rules and some questions prompt in any mode, and repeated blocked actions can pause it. Forge must set aside a blocked task instead of retrying it.
- The goal docs say an interactive session that is waiting for a usage limit to reset resumes the goal afterwards. How to set up that waiting is not yet verified.
- Headless `claude -p` is not the first choice: whether it waits out a usage limit is not confirmed. MCP servers that only the desktop app provides may be missing there.

**Safe copy of a place**

- The Roblox Studio MCP has `save_place`, which saves like Ctrl+S and never publishes. A place from Roblox gets a new version in its version history, which serves as the restore point. A local file is overwritten, so Forge copies the file first.
- It cannot save while a playtest is running, and a place never saved before needs the user.

**Jira**

- An Atlassian connector exists (`https://mcp.atlassian.com/v2/mcp`) but has not been tried yet. The setup guide walks the user through connecting it.

### Still open

- A real trial run: how long it lasts, what stops it, resume after a usage limit.
- How to keep the computer awake.
- Blender to Studio: by file import or an Open Cloud upload through the Studio MCP (documented, not tried).
- What a playtest can really do through the MCP, especially touch and gamepad input.
- Analytics: the Creator Dashboard or the Open Cloud analytics query API (documented, not tried).
