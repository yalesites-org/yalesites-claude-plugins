# YaleSites Board: Status, Priority, and Risk

**Canonical reference for reading and writing YaleSites Board fields.** If any skill's inline copy of this information disagrees with this file, this file wins.

Used by `ticket` (yalesites-ticket) and `yalesites-pr` (yalesites-dev). A team release routine, if your team runs one, can read it too. Keep the mechanics here rather than restating them per skill, so they don't drift apart.

---

## The board

| | |
|---|---|
| Org | `yalesites-org` |
| Project number | `6` |
| Project name | YaleSites Board |
| Issues repo | `yalesites-org/YaleSites-Internal` |

Status, Priority, and Risk are **GitHub Projects v2 single-select fields**. They are not issue fields, not labels, and **not reachable through the REST API**, which is why `mcp__github__create_issue`, `update_issue`, `get_issue`, `search_issues`, and `list_issues` can neither read nor write them.

Projects v2 is GraphQL-only. The `gh` CLI's `gh project` subcommands wrap that GraphQL, which is the shortest path to both reads and writes.

---

## Field options

### Status

In board order. **Capitalization matters:** `--value` is matched against the configured option text, and several options are not title-cased.

| Status | Meaning |
|--------|---------|
| `Backlog` | This item hasn't been started |
| `To Do` | This is ready to be picked up |
| `Blocked` | Work is blocked and cannot move forward |
| `In progress` | This is actively being worked on |
| `In review` | This item is in review |
| `Done` | Review is finished and the work is merged: to `develop`, to the release staging branch (`after-2260` and its successors), to an epic branch, or a hotfix to `master`. For a docs ticket, its draft is approved and staged on yalesites.yale.edu. May be closed (closed at merge) or open (merged to an epic or staging branch); release close-out closes the open ones once the release ships |

**`Done` is not the same as closed.** A ticket moves to `Done` when its work merges, including a merge into the release staging branch or an epic branch, or, for a docs ticket, when its approved draft is staged on yalesites.yale.edu. `In review` means a reviewer still has something to do, so merged work does not wait there for the branch to reach `develop` (decided 2026-10-14). A `Done` ticket may be closed or open. It is closed at merge when its PR says `Closes` and merges to the repo's default branch (`develop`, or `main` in tokens), which is what `yalesites-pr` writes. It stays open when the work merged to an epic or staging branch, where `Closes` does not fire, until someone confirms the release shipped and closes it (the team's release routine, if your team runs one, or a person by hand). Either way, the milestone says which release the work ships in, so anything that works a release from the board should read `Done` tickets on the milestone in both states.

**Retired statuses.** `Ready for Release (in dev)` was retired on 2026-09-23 (YaleSites-Internal#1778), because milestones now mark the release. `Ready For Work` is not a board status either. It survives only as a catch-all *milestone* name. Setting either as a Status fails.

There is **no `Forming` status.** Older skill text listed one. If you see `forming` referenced, it is a label or an informal signal, not a board Status.

### Priority

`Hotfix` · `High` · `Medium` · `Low`

Priority is the order within a milestone, not the timing; the milestone is the timing. Agents pick up work in this order. See "Priority and the agent pickup order" in `routing.md`.

### Risk

`Low` · `Medium` · `High`. What each level means is in `references/issue-format.md` ("4. Risk").

**Size is retired** (2026-10-28). Don't set it, and don't flag tickets that lack it. Older tickets may still show a Size value until the field is removed from the board.

---

## Prerequisites

`gh` must be installed, authenticated, and hold the **`project` scope**. `read:project` alone can read the board but **cannot write to it**.

```bash
gh auth status
```

If the scope is missing, the user can add it themselves (this is an interactive browser flow, so it cannot be run unattended):

```bash
gh auth refresh -h github.com -s project,repo,read:org,workflow,gist
```

`refresh` keeps the scopes the token already has, and listing the full set makes it safe to re-run. Only a new machine or a revoked token needs a fresh login, and then with the same scopes: `gh auth login -h github.com -s project,repo,read:org,workflow,gist`. Never suggest plain `gh auth login`: it resets the token to GitHub's default scopes and silently drops `project`.

If `gh` is unavailable or unauthorized, **do not troubleshoot the user's setup mid-task**, and do not reach for labels. Finish the parts that don't need the board, then hand the user the exact field values to set by hand, per "No `gh`: hand the fields to the user" at the bottom of this file.

---

## Reading

Confirm the current option lists (do this rather than trusting any inline copy, if there's reason to think the board changed):

```bash
gh project field-list 6 --owner yalesites-org
```

Read one issue's current field values:

```bash
gh project item-list 6 --owner yalesites-org --format json --limit 500
```

`item-list` returns every item, so filter client-side by issue URL or number. For a single issue, GraphQL is more direct:

```bash
gh api graphql -f query='query { repository(owner:"yalesites-org", name:"YaleSites-Internal") { issue(number:NNN) { projectItems(first:10) { nodes { project { number } fieldValueByName(name:"Status") { ... on ProjectV2ItemFieldSingleSelectValue { name } } } } } } }'
```

---

## Writing

Two steps. Both are safe to repeat.

**1 and 2. Put the issue on the board and set the fields in one go.** Safe to repeat.

```bash
scripts/set-board-fields.sh <issue-number> Status="In review" Priority=High Risk=Medium
```

It adds the issue if needed, sets every field in one call, and prints what the board now says. Prefer it to `gh project item-edit --url`, which looks the item up again on every call. On this board that's expensive, and a batch of tickets hits GitHub's per-minute limit partway through (2026-10-28: a 4-phase feature stopped twice).

**Read before you write when the transition is conditional.** If the rule is "move to X only if it isn't already X," check current status first rather than writing unconditionally, so the board's updated timestamp and activity feed stay meaningful.

**On failure, don't retry.** Any error (auth, scope, renamed option, issue not on the board) means stop writing, tell the user `gh` wasn't usable, and hand them the values to set by hand. A retry loop against a permissions problem just burns turns.

**3. Read it back.** A write that returned no error is not proof the field is set. Confirm every field you wrote, in one query:

```bash
gh api graphql -f query='query($n:Int!){repository(owner:"yalesites-org",name:"YaleSites-Internal"){issue(number:$n){issueType{name} milestone{title} assignees(first:5){nodes{login}} projectItems(first:5){nodes{project{number} fieldValues(first:20){nodes{... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}}}}}}}}}' -F n=<number>
```

Anything missing or wrong gets fixed before the ticket is reported as done. Say which field it was.

---

## Lifecycle: who sets what, and when

The board is only as accurate as the transitions we actually perform. Ownership is split between skills and GitHub Actions in `yalesites-org/YaleSites-Internal/.github/workflows/`.

| Transition | Trigger | Owner | State |
|---|---|---|---|
| Ticket created or groomed | PM sets Status/Priority/Risk | `ticket` skill | Working |
| Work starts → `In progress` | Dev picks up the ticket | *(nothing)* | **Genuine gap** |
| PR opened → `In review` | PR(s) created for the issue | `yalesites-pr` skill | Working |
| PR reviewed | Approve or request changes | `pr-feedback` skill (yalesites-review plugin) | Labels only, board untouched by design |
| PR merged → PR's own card to `Done` | PR merges | Board workflow "Pull request merged" | Working. Moves the PR card only, not the linked ticket |
| Merged to `develop` → ticket to `Done` | PR merges | Workflow `02-pr-status-monitor` | **Built but dormant** (see YaleSites-Internal#1385) |
| Docs draft approved and staged → ticket to `Done` | Draft built on yalesites.yale.edu | Whoever stages the draft (by hand, or a docs routine if your team runs one) | Working |
| PR with `Closes` merged to the default branch → ticket closed | PR merges | GitHub's closing keywords (`yalesites-pr` writes `Closes`) | Working. Does not fire on a merge to an epic or staging branch |
| Release ships → open `Done` ticket closed | Release merged to `master` | Release close-out: by hand, or a release routine if your team runs one | Working. Closes what `Closes` did not |
| Status set to `Done` → issue closed | Board change | Workflow `06-close-issue-when-done` | **Dormant** (see the release close-out row above). Must stay that way |
| Status set to `Done` → issue closed | Board change | Board workflow "Auto-close issue" | **Off by design** since 2026-09-23. Turning it on closes tickets before they ship |
| Trigger label → board field | Label applied | Workflow `07-label-to-project-fields` | **Not used by any skill.** See "Why there is no label fallback" below |

**Workflow 02 is written correctly but has never fired on real work.** It last ran 2026-01-06. Two independent causes, either fatal on its own:

1. **Wrong repo for the trigger.** It uses `on: pull_request` but lives in `YaleSites-Internal`, while the actual PRs are in `yalesites-project`, `atomic`, and `component-library-twig`. A `pull_request` event only fires in the repo containing the PR, so it never sees them.
2. **Inverted dry-run default.** `const dryRun = '${{ github.event.inputs.dry_run }}' !== 'false'` evaluates to `true` on any non-`workflow_dispatch` event, because `inputs` doesn't exist there and the expression renders as `''`. Every automatic run would make no changes even if it fired.

Workflows `03-pr-link-creator` and `04-release-test-extractor` are dormant for the same reasons.

**Practical consequence:** treat `Done` as **not reliably set** until workflow 02 is fixed, since tickets reach it by hand. This is why release close-out infers release-readiness from the confirmed PR list rather than querying board Status.

**Closed at merge is expected.** A ticket closed by its PR's `Closes` line drops off the Board view, which filters on `state:open`, before its release ships. That is accepted (yalesites-org/yalesites-claude-plugins#125). The milestone keeps it in the release, so release testing and close-out still find it as long as they read closed `Done` tickets on the milestone too.

**Do not invent transitions.** If a skill's own instructions don't tell you to move a ticket, don't move it. Changing board state out from under a developer is worse than a stale board.

---

## No `gh`: hand the fields to the user

Skills write Status, Priority, and Risk **only** through the board's own fields (`scripts/set-board-fields.sh`, or `gh project item-edit` for a one-off). There is no label fallback.

When `gh` is missing, unauthenticated, or lacks the `project` scope:

1. Create or update the issue itself through whatever path works (the GitHub connector can create issues, set the milestone, assignees, and labels).
2. Tell the user, in one short block, the exact values to set on the YaleSites Board, with the issue link. For example: `Status: Backlog, Priority: Medium, Risk: Low`.
3. Mention `gh auth refresh -h github.com -s project,repo,read:org,workflow,gist` as the durable fix, once (`gh auth login -h github.com -s project,repo,read:org,workflow,gist` only on a new machine or a revoked token, never plain `gh auth login`, which drops `project`). `/yalesites-ticket:onboard` walks them through it.
4. Do not report the ticket as complete until the user confirms the fields are set, or says they will do it.

### Why there is no label fallback

Older versions of this skill applied `status:*` / `priority:*` / `size:*` labels and relied on workflow `07-label-to-project-fields` to copy them onto the board. That never worked for skill-created tickets. The workflow's mappings expect a space after the colon (`priority: medium`), and the repo's labels have none (`priority:medium`). The workflow logged "No label mappings matched" and left both the label and an empty board field behind. On 2026-10-05, about 30 open tickets were carrying these labels with no matching board field.

**Never apply these labels.** A `priority:*`, `size:*`, or `status:*` label on a ticket is a sign the board field was never set. A backlog audit, if your team runs one, reports them for that reason.
