<div align="center">

# OpenGameForge

**From imagination to playable reality.**

Open-source Claude Code skills that will guide you from a game idea to a playable game.

![Status](https://img.shields.io/badge/status-early%20development-orange)
![First engine](https://img.shields.io/badge/first%20engine-Roblox-red)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

</div>

> [!NOTE]
> OpenGameForge is in early development. All 16 commands for Roblox are written.
> `start`, `design`, `plan`, `economy` and `hud` have been tried on sample projects.
> The rest have **not been tried on a real game yet**: use them on a copy first.
> The [specification](docs/spec.md) describes what is being built.

## Try it

You need Claude Code and Roblox Studio with its MCP server. `/forge:start` helps you connect them.

Install it in Claude Code:

```bash
claude plugin marketplace add PrzemyslawKuca/open-game-forge
```

```bash
claude plugin install forge@open-game-forge
```

To get newer versions, run `claude plugin update forge@open-game-forge`.

Then open Claude Code in the folder of your game and run `/forge:start`. From there Forge leads: after each step it moves to the next and asks only for your decisions, so the commands below are for jumping to something. It connects to Studio, records your project in a `forge/` folder and, for an existing game, writes a short map of how it works.

Next comes `/forge:design`, which proposes a whole concept, with a genre, a style and a name, for you to change, can work from your pictures, and saves the result as `forge/design.md`.

Then `/forge:prototype`, an honest check of the idea and a small playable demo, built in an empty place.

Then `/forge:plan` splits the design into milestones and tasks, tracked in local files, GitHub or Jira (the last two are not tested yet).

Finally, `/forge:build` works through the tasks in your game, several independent ones at once, with your approval along the way or on its own. It never publishes.

At any point after the design, run `/forge:economy` to simulate a crowd of players and find where they get too many or too few resources. The simulation runs on your computer, so a hundred players cost no more tokens than one. It needs Python 3.

Run `/forge:hud` to design the interface and compare mockups for phone, tablet, computer and console.

Run `/forge:playtest` to have Claude play the game as a new player and report what blocks or confuses them.

Later, as your game needs them:

| Command | For |
|---|---|
| `/forge:model`, `/forge:animate`, `/forge:audio` | models, movement and sound in your game's style |
| `/forge:effects` | light, atmosphere, particles and other visual effects |
| `/forge:localize` | other languages |
| `/forge:audit` | cheating, lost progress and performance on phones |
| `/forge:publish` | getting ready for release; you press Publish |
| `/forge:analytics` | what real players do |

`build`, `model`, `animate`, `audio`, `effects`, `localize` and event recording in `analytics` change your game, and make a restore point first. `prototype` builds only in an empty place. Playing a game can write to its saved data, so Forge asks about that first.

## Your notes in Obsidian

Everything Forge knows about your game is Markdown in the `forge/` folder: the design, style guide, decisions, tasks and reports, linked to each other. Open it in [Obsidian](https://obsidian.md) with **Open folder as vault**, or keep your game folder inside a vault you already have. What you edit there, Forge reads. Each mechanic, currency, place and character has its own linked note, and Forge draws them as a graph you can open, so you see how your game fits together.

## Why

Making a game takes design, programming, 3D modelling, interface work, balancing and testing.
AI can help with each of them, but the pieces rarely connect.
OpenGameForge aims to bring them into one guided workflow, so that what you can make is limited by your imagination, not by technical complexity.

## Principles

- **Open source first:** built in the open, ready for collaboration.
- **Human creativity first:** AI helps creators, it does not replace them.
- **Accessibility:** lower the technical barrier to making games.
- **Interoperability:** connect existing tools instead of reinventing them.
- **Start small:** experiment, learn and grow.

## What it will do

OpenGameForge ships as a Claude Code plugin called `forge` ("Forge" for short). It will:

- **Works as a creative partner.** Helps with the concept, genre, name, story and visual style, and adapts to your screenshots and models.
- **Guides beginners** one question at a time, with a recommended answer for each.
- **Plans the work** as tasks in Jira, GitHub or local files.
- **Builds it**, with your approval along the way or on its own overnight. It never publishes without asking.
- **Tests it** by playing the game and simulating its economy, then reports problems with proposed fixes.
- **Works on new and existing games.**

## Requirements

Claude Code and Roblox Studio with its MCP server. Python 3 for `/forge:economy`, `/forge:hud` and the game's graph.
Blender with its MCP server is optional. Jira or GitHub only if you track tasks there.
If something is missing, Forge installs it with your approval or walks you through it. Setup on Windows is not tested yet.

## Commands

All are written. See the note above for which have been tried.

| Command | Purpose | Stage |
|---|---|---|
| `/forge:start` | Find where the project is and lead to the next step | 1 |
| `/forge:design` | Shape the game idea | 1 |
| `/forge:prototype` | Try the idea as a small playable demo | 1 |
| `/forge:plan` | Turn the design into tasks | 1 |
| `/forge:build` | Work through the tasks | 1 |
| `/forge:playtest` | Play the game and find blockers | 2 |
| `/forge:economy` | Simulate players and balance the economy | 2 |
| `/forge:hud` | Design the interface for phones, tablets, computers and consoles | 2 |
| `/forge:model` | Make models with Studio generators or Blender, or bring your own | 3 |
| `/forge:animate` | Animate characters, objects and interface | 3 |
| `/forge:effects` | Light, atmosphere and visual effects | 3 |
| `/forge:audit` | Check security, saved data and performance | 3 |
| `/forge:publish` | Prepare a release | 3 |
| `/forge:analytics` | Compare what players do with the plan | 3 |
| `/forge:localize` | Translate the game | 3 |
| `/forge:audio` | Add music and sound effects | 3 |

See the [specification](docs/spec.md#3-commands) for what each one produces.

## Engines

| Engine | Status |
|---|---|
| Roblox | first target |
| Unity | planned |
| Unreal Engine | planned |

The commands stay the same for every engine. Only the [engine adapter](plugins/forge/engines/README.md) changes.

## Roadmap

- [x] Agree the scope and write the specification
- [ ] **Stage 1:** from idea to a playable Roblox game
- [ ] **Stage 2:** playtesting, economy and interface
- [ ] **Stage 3:** models, animation, audit, publishing, analytics, translations, audio, effects
- [ ] **Later:** Unity and Unreal Engine

## Repository layout

```
.claude-plugin/marketplace.json   plugin catalogue
plugins/forge/
  skills/                         one folder per command
  core/                           rules shared by all commands
  engines/                        one adapter per engine
docs/spec.md                      specification
```

## Contributing

Ideas, use cases and experience with AI-assisted game development are welcome.
Open an issue, or read [CONTRIBUTING.md](CONTRIBUTING.md) before sending a pull request.

## About

Started by [Przemysław Kuca](https://github.com/PrzemyslawKuca), a full-stack developer interested in AI, automation and game development.

Released under the [MIT License](LICENSE).
