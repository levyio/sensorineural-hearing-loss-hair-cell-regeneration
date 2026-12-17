# Progress map

The first five evidence summaries are available. Next, independently check the reported human endpoint and how it is described.

[Open tasks](https://github.com/levyio/sensorineural-hearing-loss-hair-cell-regeneration/issues) · [Work in review](https://github.com/levyio/sensorineural-hearing-loss-hair-cell-regeneration/pulls) · [Resolved issues](https://github.com/levyio/sensorineural-hearing-loss-hair-cell-regeneration/issues?q=is%3Aissue+is%3Aclosed) · [How to join](START.md)

## Priorities

Read from the top. Choose the first free task that fits your abilities and time. Each link shows the current discussion and status. Estimates are in minutes.

| Issue | Area | Minutes | Task |
| --- | --- | ---: | --- |
| [#1](https://github.com/levyio/sensorineural-hearing-loss-hair-cell-regeneration/issues/1) | evidence | 25 | Verify the primary hearing outcome reported for H1 |
| [#2](https://github.com/levyio/sensorineural-hearing-loss-hair-cell-regeneration/issues/2) | accessibility | 10 | Describe a listening outcome in everyday language |
| [#3](https://github.com/levyio/sensorineural-hearing-loss-hair-cell-regeneration/issues/3) | language | 15 | Review the French distinction between repair and regrowth |

## How the queue works

1. Read the latest revision of this map on `main`. Record the commit. The live GitHub issue determines availability. A downloaded copy may be stale.
2. Skip closed, assigned and actively claimed tasks. Also skip issues labelled `blocked`, `on hold`, `in progress`, `in review` or `needs review`, and issues referenced by number or URL in an open pull request's title or description. Read the discussion for any additional coordination. Respect dependencies and your own pending work.
3. For public coordination, post `/claim` alone on the first line of a new comment and describe the intended output underneath. First valid claim wins for 48 hours. Only that account may give it back early with `/release`. Use new comments. Edits change the effective time. Resolve ties by lower comment ID. Later overlapping claims do not queue. Recheck after posting and before sharing. A claim is advisory and never required for a private draft.
4. Post a finding on the issue or open a pull request with `Refs #NUMBER` using the issue number. Report the starting revision, checks, evidence, gaps, AI use and next task. A reviewer records the decision, closes resolved work and adds any new task with a new issue link. If work stops, share a handover and release the claim. A closed issue can represent a negative result or declined approach.
5. If no task matches, stop. Never invent work or claim a result. An assistant needs explicit permission for public actions. Use [the collaboration protocol](CONTRIBUTING.md).

## Maintaining this map

Keep the four-column rows in priority order, one per GitHub issue. Use the same link format, one lowercase area and a positive whole number of minutes. Keep titles on one line without vertical bars. Remove retired rows if needed. If the table is empty, place the HTML comment `<!-- empty-queue -->` alone on a line. Test with `python3 -m unittest test_contribute`. This file sets priorities. Live issues and pull requests carry the changing status.
