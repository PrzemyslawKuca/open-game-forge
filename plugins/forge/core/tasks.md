# Tasks

The plan is a list of milestones, each a list of tasks. `/forge:plan` writes it,
`/forge:build` works through it.

## plan.md

`forge/plan.md` is the index, whichever tracker is used. Read it before planning
or building, so nothing is created twice.

```markdown
# Plan

Tracker: local | github <owner/repo> | jira <project key>

## Milestone 1: <name>
Playable after it: <what the user can do and judge>

| No | Title | Feature | Issue | Status |
|---|---|---|---|---|
| 001 | <title> | base | <issue number or key, empty for local> | todo |
```

`Feature` is `base` for the first version, or the name of a `## Feature:` section
in the design. Numbers are never reused.

## Milestones

Each ends in something the user can play and judge. The first is the smallest
playable core loop. Later ones add to it, in the order that teaches the most.

## A task

Small enough to finish and check in one go, and understandable without the
conversation that created it.

| Field | Content |
|---|---|
| Title | what will exist afterwards |
| Goal | why, and what to do, naming the parts of the design it serves |
| Acceptance criteria | checks with a yes or no answer |
| Depends on | task numbers, or none |
| Milestone | which one |
| Feature | as in `plan.md` |
| Status | `todo`, `doing`, `blocked`, `done` or `dropped` (these words stay in English) |
| Needs user | empty, or what only the user can decide, approve or do |

Fill **Needs user** for anything on the approval list in `safety.md` and for
matters of taste. An unattended run sets such a task aside, so keep it apart from
work that others depend on. What every other task depends on, such as a restore
point, is done while the user is present, before an automatic run.

## Trackers

The user picks one.

**Before writing to GitHub or Jira**, name the repository or project, warn if it
is public, and get approval: this writes to the user's account. Add each issue to
`plan.md` as soon as it exists, and check for an issue with the same number before
creating one, so an interrupted run does not duplicate it.

When a tracker cannot be reached, walk the user through its setup, one step at a
time, or offer local files. Adding a connector needs approval.

### Local

One file per task, `forge/tasks/001-short-name.md`, with the fields above.

### GitHub

Needs `gh` signed in (`gh auth status`) and a repository for the **game**.
Creating a repository needs approval; suggest a private one. One issue per task,
titled `[001] <title>`, with the fields in its body, and a GitHub milestone per
milestone. `doing` and `blocked` are labels; `done` closes the issue.

### Jira

Needs the Atlassian MCP connector (<https://mcp.atlassian.com/v2/mcp>). One issue
per task, titled `[001] <title>`, with the fields in its description. Forge has
not verified this path: check what the connector's tools accept, and keep in
`plan.md` whatever Jira cannot hold.
