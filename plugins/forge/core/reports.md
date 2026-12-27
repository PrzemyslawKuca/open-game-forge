# Reports

Reports live in `forge/reports/`, are short, and are written in the user's language.

## Test report

| Result | Evidence | Problem | Proposed fix |
|---|---|---|---|

One row per check. **Result** is pass, fail or not checked. **Evidence** is what you
saw: console output, a screenshot, a value. Never mark a check passed without it.

## Run report

`forge/reports/run-<YYYY-MM-DD>-<n>.md`, written when a run stops for any reason:

- what was done, with its test report,
- what was set aside and why,
- proposals awaiting a decision,
- how to try the result, step by step,
- what to do next.
