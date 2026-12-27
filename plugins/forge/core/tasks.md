# Tasks

The plan is a list of milestones, each a list of tasks. `/forge:plan` writes it,
`/forge:build` works through it.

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
| Status | todo, doing, blocked, done |
| Needs user | empty, or what only the user can decide, approve or do |

Fill **Needs user** for anything on the approval list in `safety.md` and for
matters of taste. An unattended run sets such a task aside, so keep it apart from
work that others depend on.

## Trackers

The user picks one. `state.md` records it, and the mapping from task number to
issue for GitHub and Jira.

### Local

One file per task, `forge/tasks/001-short-name.md`, with the fields above, and
`forge/tasks/README.md` listing number, title, milestone and status.

### GitHub

Needs `gh` signed in (`gh auth status`) and a repository for the **game**. Ask
which one. Creating a repository needs approval; suggest a private one. One issue
per task, a GitHub milestone per milestone, dependencies written in the body.

### Jira

Needs the Atlassian MCP connector (<https://mcp.atlassian.com/v2/mcp>). Ask for
the project. One issue per task. Forge has not verified this path: check what the
connector's tools actually accept.

Creating issues writes to the user's account: show the plan and get approval first.
