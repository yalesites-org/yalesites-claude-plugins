# YaleSites routing rules

**Canonical reference for who owns what, and how work waits on a person.** The `ticket` skill reads it when it scopes a feature. If a skill's inline copy disagrees with this file, this file wins.

**The router is optional.** The router is a scheduled routine some teams run to hand phases off and post a daily brief. It does not ship in this plugin, and the `ticket` skill does not need it. Where this file says "the router," it describes what that routine does if your team runs it. Without it, a person makes the same moves by hand: moving a phase child to `To Do` when its blockers finish, and checking open `needs-decision` and `follow-up` items.

When an owner changes, edit the table here. Nothing else needs to change.

Background: yalesites-org/YaleSites-Internal#1915 (the AI-native process plan). Where it runs, v0 of the router runs as a scheduled Claude routine instead of the GitHub Action in that plan. It can move to an Action once these rules settle.

---

## Feature epics: a parent issue, one child per phase

A feature almost never fits in one ticket. It needs some mix of UX, design, development, QA, visual regression, and docs, often from different people. So a feature gets a feature epic up front (Issue Type `Feature`, title `Feature: <name>`, no `epic` label), with one child ticket per phase that applies. Any ticket with sub-issues is an epic: a feature epic runs its phases as the chain below, and a topic epic (Issue Type `Epic`, title `Epic: <name>`) groups work on one subject with no fixed order and no hand-offs. A feature epic can sit under a topic epic. This file still says "feature parent" for the feature epic and "phase child" for its stage tickets. Small enhancements that one developer can build from one AC list stay single tickets. The `ticket` skill decides which with the user.

### Phases and default owners

| Phase | Key | Default owner | Blocked by | Gate | Done when |
|---|---|---|---|---|---|
| UX | `ux` | `miketullo95` (Michael) | nothing | auto | Flows or research findings are attached and the owner closes the ticket |
| Design | `design` | `miketullo95` (Michael) | `ux` | auto | Designs are attached and the owner closes the ticket |
| Development | `dev` | `dblanken-yale` (Dave). `vinmassaro` for CI, deploy, and upgrade work | `design` | `miketullo95`: design is approved | PRs merge. Merge automation sets Done; the router closes it if your team runs one, otherwise the owner does. When the stage has Dev pieces, it is done when the feature epic's integration PR merges to `develop` |
| QA | `qa` | `miketullo95` (functional review on the multidev) | `dev` | auto | The owner signs off and closes the ticket |
| Docs | `docs` | `miketullo95` (drafts on yalesites.yale.edu). Chris and Rachel for comms | `qa` | `miketullo95`: feature is accepted | The docs draft is staged and the owner closes the ticket. Publishing waits for the release |
| Visreg stories | `visreg` | `dblanken-yale` | `docs` | auto | Storybook visreg stories exist, Chromatic baselines are updated or the diff is approved, and the ticket is closed |
| Visreg site pages | `visreg-site` | `miketullo95` | `visreg` | `release` | The `/blocks-for-visreg` pages show the feature and the owner closes the ticket |

The rows are in chain order. Each phase waits on the one above it.

Rules:

- **Create only the phases that apply.** Most features skip one or more. Which ones apply depends on the feature.
- **One straight chain.** Every phase is blocked by the phase before it, in the table's order: UX, Design, Development, QA, Docs, Visreg stories, Visreg site pages. Nothing runs in parallel.
- **Blocked by skips missing phases.** A phase is blocked by the nearest phase above it that was created. If there is no Design child, Development is blocked by UX. If there is no QA child, Docs is blocked by Development. The first phase created is blocked by nothing.
- **A phase starts only when the one before it is closed.** Finishing a phase means closing its ticket, not just setting Done. A phase child left in `Done` (usually Development, where merge automation sets Done) gets closed by the router if your team runs one, otherwise by its owner, and only then counts as finished. Closing at Done is for phase children only: every other ticket stays open in `Done` until the release ships and someone confirms and closes it.
- **Milestones.** Every phase goes in the parent's milestone except Visreg site pages, which goes in the **next** release milestone (see the `release` gate below).
- **Visreg is two phases, because the work lands at two different times.** Storybook stories are code that ships with the feature, so they go in the feature's release. Pages on the visreg site (`/blocks-for-visreg`) can't be built until the feature is live, so they wait for the release. A feature that needs both gets both children.
- **The `release` gate.** A phase gated on `release` waits for the feature's release, not a person. It goes in the **next** release milestone after the parent's (that is when its work can actually finish), starts in `Blocked`, and the router moves it to `To Do` once its blockers are closed and the parent milestone's release date has passed.
- **Dave's phases get `claude` when they move to `To Do`.** Whenever a phase child assigned to `dblanken-yale` moves to `To Do` (the router's hand-off, a gatekeeper's approval, or a first phase at creation), it also gets the `claude` label so Dave's agent picks it up. It never gets `claude` while it sits in `Backlog` or `Blocked`.
- **Scope changes travel.** When a phase finishes and its work changed the feature's scope (an AC dropped, added, or reworded; a decision that changes what a later phase builds), update the feature parent and every open phase child to match before closing it. The `ticket` skill's "Finishing a phase" covers how.
- **Product calls are not a phase.** They come up inside any phase and go through `needs-decision` (below). The decider is `miketullo95` unless the block names someone else.
- **Gates.** A phase with a handle in the Gate column needs that person's go before it starts. When its blockers finish, the router does not move it. It lists it under "Waiting on a go" instead. `auto` means the router moves it on its own. Gates are set per phase here, so adding or removing one is a one-cell edit.
- **Defaults, not rules.** Reassign any child when the work calls for it (April, `atiddei`, can still take a UX phase by hand). The router only assigns the default owner when a child it promotes has no assignee.
- Default owners as of 2026-12-17: Dave on Development and Visreg stories, Michael on UX, Design, QA, Docs, and Visreg site pages.

### How a phase child is marked

Each phase child carries the phase in its title and in its machine block:

- **Title:** `<Feature name>: <Phase>`, e.g. `Office Hours: Docs`. The parent is `Feature: Office Hours block`. A phase may have more than one child.
- **Machine block:** the closing `<!-- yalesites:agent -->` block includes `phase: ux` (the Key column) and `parent: yalesites-org/YaleSites-Internal#NNNN`.
- **Dev pieces are not phase children.** When the Development child is broken into pieces (sub-issues of it, one repo each), the pieces carry `parent:` (the Development child) and `repo:`, but never a `phase:` line, so routing leaves them alone. The Development child keeps its `phase: dev` line and is the only stage ticket that may have sub-issues. "Breaking up the Dev stage" in `references/feature.md` has the rules.

The router finds phase children through the `phase:` line, not the title, so a renamed ticket still routes.

### Wiring

- Each child is a direct native **sub-issue** of the feature parent.
- Order is set with native **"blocked by"** dependencies, per the table above. Not a checklist.
- The first phase starts in `To Do`, assigned to its owner. Every later phase starts in `Backlog`, assigned to its owner. The router moves each one to `To Do` when all its blockers are closed. A `release`-gated phase starts in `Blocked` instead (see the gate rule above).

A phase is "done" for routing when its ticket is **closed**. UX, Design, QA, Docs, and Visreg site pages have no PR to merge, so their owners close the ticket by hand when they finish. A phase child left in `Done` but open is closed by the router on its next run, then handed off. Without the router, its owner closes it.

---

## Intake: who grooms, and what everyone else files

Grooming a ticket means making product calls: priority, scope, phases, milestone, who builds it. Those calls belong to the groomers below. Everyone else files what they know and hands it off.

| Groomer | Handle | Grooms |
|---|---|---|
| Michael | `miketullo95` | Everything |
| Dave | `dblanken-yale` | Dev-only work (Issue Type `Task` or `Bug` with no user-facing change) |

When someone who is not a groomer runs the `ticket` skill:

| They're filing | They get | Labels and fields |
|---|---|---|
| A feature request or enhancement (new or changed functionality) | An **intake stub**: what was asked, who asked, where it came from, why it matters | Title `Feature Request: ...`, Issue Type `Feature`, `forming`, Status `Backlog`. No Priority, Risk, milestone, assignee, or `claude` |
| A bug, or comms, docs, or training work | A full ticket, as today | Everything except Priority, which a groomer sets |

**`forming` is the intake label.** It means "filed, not yet groomed." Every open `forming` ticket shows in the router brief's Intake section, if your team runs the router. Grooming removes it.

Tickets with no Priority filed in the last 30 days by someone who isn't a groomer also show under Intake as "Needs a priority."

---

## Priority and the agent pickup order

Milestone and Priority answer different questions. Don't make one stand in for the other.

- **Milestone = when.** The release a ticket ships in. No milestone means we haven't committed to it yet.
- **Priority = what goes first.** The order inside a milestone, and which unscheduled tickets we pull in first when we plan the next release. `High`, `Medium`, and `Low` are about importance, not timing.
- **`Hotfix` is the one exception.** It jumps ahead of every milestone and ships on its own.

Priority is also how every agent orders its work, whoever runs it. When an agent picks its own next ticket, nobody hands it one: it picks from its pool in this order. A person can still point an agent at a specific ticket, and that skips the order.

1. **Rework.** Its own PRs that came back with `needs work`.
2. **`Hotfix`**: any ticket with `Hotfix` Priority, whatever the milestone, even none, plus any ticket in an open `MM-DD-YY Hotfix` milestone. Grooming still gives a Hotfix its `MM-DD-YY Hotfix` milestone (see "Milestone" in `references/fields.md`), but a missing one never holds a Hotfix back.
3. **The current milestone**: the open dated release milestone (the `MM-DD-YY ... Release` shape in "Milestone" in `references/fields.md`) with the soonest due date. Hotfix milestones never count here, since they are due a week after the hotfix and would sort ahead of the release; step 2 already covers them. Order it `High` then `Medium` then `Low`. A ticket with no Priority goes last, after `Low`, since nobody has groomed it yet.
4. **The next milestone**: the dated release milestone after the current one, in the same order, only once the current one has nothing left it can take: every ticket still open in it is assigned to someone else, blocked, waiting on a `needs-decision`, or already has an open PR. During an RC window, next-release work doesn't merge to `develop`.
5. **Never a ticket with no milestone, except a `Hotfix`** (step 2). A person schedules it first.
6. **Never a new embed provider without its approval comment** (see "New embed providers"), whatever its Priority, milestone, or labels.

Ties go to lower Risk (a board field since 2026-10-28). When Risk isn't set, the older ticket wins.

**The team cap.** Every open yalesites-project PR uses one of Pantheon's 25 multidevs, and the whole team shares them. When 25 or more yalesites-project PRs are open, agents stop taking new work and only do rework and `Hotfix` tickets. A person can wave through something that's clearly urgent. It's a soft cap on purpose: it doesn't matter whether those PRs are waiting on review, approved, or in rework. A closed PR's multidev lives until the next deploy, so the open count can run a little low.

This order is the rule for every agent. Change it here, not in one person's agent setup.

## Lane floors

Each developer should always have work ready to start. A lane's floor is the fewest tickets that person should have in `To Do`, assigned to them, at any time. In progress and In review don't count: the floor is about what they can pick up next. Communications tickets never count toward a floor and are never candidates.

| Person | Handle | Floor (To Do) | Approves top-ups | Areas |
|---|---|---|---|---|
| Laura | `laura-johnson` | 2 | `miketullo95` | `CSV`, `import`, `export`, `migration`, `dashboard`, `manage content`, `people`, `taxonomy`, `profile` |
| Dave | `dblanken-yale` | 5 | `miketullo95` | |

- **The router flags, a person assigns.** When a lane is under its floor, the brief lists it under "Lane floors" with up to 5 candidate tickets. The approver checks fit (skills, hours, context) and tops up the lane by assigning a ticket to that person and moving it to `To Do`. The router never assigns a candidate.
- **Candidates** are open YaleSites-Internal tickets on the board, in `Backlog` or `To Do`, with no assignee and a Priority set. They skip epics, Communications, feature parents (anything with sub-issues), `forming`, `needs-decision`, `follow-up`, anything blocked by an open ticket, and anything with an open PR. Embed tickets without an approval are left out too (see "New embed providers").
- **Order.** A lane with no Areas sorts like the agent pickup order: `Hotfix` first, then by milestone due date (no milestone last), Priority, and Risk, oldest first on a tie. A lane with Areas sorts for fit instead, in four groups, each in pickup order:
  1. Bugs.
  2. Features whose title matches one of the person's Areas (title keywords as whole words, any case; a plural `s` still matches).
  3. `Low` Priority work.
  4. Everything else.
- **Laura's lane.** Laura is external and works about 8 hours a week, so her tickets move week to week. Give her bugs first, then features in areas she has built before (her Areas), then work that is `Low` Priority or well siloed: something that can sit half-done for a week without blocking anyone. The router can't tell siloed work from its title, so the approver checks that. Add an Area when she builds something new.
- **Why Friday matters.** The router runs every weekday, so a short lane shows on Friday's brief in time to top it up before Monday. Monday's agenda counts the lanes under their floor.
- Change a floor or an approver here. Remove a row to stop watching that lane.

## New embed providers

Every new Embed block provider needs `miketullo95`'s explicit approval before anyone builds it. Each one adds a third party that runs on every YaleSites site that uses it, so it is a platform call, not a grooming call.

- **Which tickets.** Any ticket titled `Embed:` or `Embed Request:` (including with `Hotfix:` stacked in front), or that is a sub-issue of the Embed Requests epic (yalesites-org/YaleSites-Internal#1373). Bugs on embeds that already ship are not covered.
- **How to ask.** Raise a `needs-decision` for `miketullo95` on the ticket (see the blocks below), asking whether to add the provider.
- **How it's approved.** `miketullo95` replies `## Decision: approved, decided by Michael on <date>. Reason: ...` and removes `needs-decision`. That comment is the approval. Nothing else counts: not a Priority, a milestone, the `claude` label, or a Status of `To Do`.
- **Until then.** No `claude` label, no assignee, and no agent or lane floor picks it up. The router checks for the approval comment before it lists an embed ticket as a lane floor candidate.

## Waiting on a person: `needs-decision` and `follow-up`

Two labels, on issues and PRs, in every YaleSites repo. Each one comes with a block in the body (or in a comment) that names who owes what.

| Label | Means | Example |
|---|---|---|
| `needs-decision` | Someone must make a choice before work can go on | Which filter layout ships first |
| `follow-up` | Someone owes an action: a reply, a test, a review, a check-in with a requester | Confirm the card layout on mobile |

`needs-decision` replaces `question`. Leave `question` on old items for now. The router reads it as a decision with no block.

### The blocks

Put the block in the issue body when you file it, or in a comment when you raise it later. Keep it on two lines so it reads well and is easy to parse.

```markdown
## Decision needed
**Question:** ...   **Options:** (a) ... (b) ...   **Recommendation:** ...
**Decides:** @miketullo95   **Needed by:** 2026-11-03   **Raised by:** Dave's agent, on yalesites-org/yalesites-project#1517
```

```markdown
## Follow-up needed
**Who:** @atiddei   **What:** confirm the card layout works on mobile
**By:** 2026-11-03   **Raised by:** router, from yalesites-org/YaleSites-Internal#1234
```

- **Who / Decides:** one GitHub handle. The router groups by this. If it is missing, the router falls back to the assignee and lists the item under "No owner named."
- **By / Needed by:** an ISO date. If it is missing, the router uses 5 working days from when the label went on.
- **One open block per label per item.** A second ask on the same item is a second comment with its own block.

### Closing one out

- **Decision:** reply with `## Decision: (b), decided by Michael on 2026-11-03. Reason: ...` and remove `needs-decision`.
- **Follow-up:** reply with what was done and remove `follow-up`.

The label is the switch. The router treats a block with no label as closed.

---

## Approving or sending back a gated phase

- **Approve:** move the phase child to `To Do` on the board, and assign the default owner if nobody is assigned. If the child is Dave's, add `claude` too. The router never sees it as waiting again.
- **Send back:** post a `## Follow-up needed` block on the gated child naming who owes the fix (usually the owner of the phase before it), and add `follow-up`. The child stays in `Backlog`, drops out of "Waiting on a go," and shows under that person in the brief. When they finish and remove the label, it comes back to the gate.

A gated child with an open `needs-decision` is held the same way until the decision is made.

## What the router may change

The router runs unattended, so its writes are a short, fixed list. Anything not on it goes in the brief as a suggestion for a person.

| Write | When |
|---|---|
| Close a phase child | It is open with board Status `Done` and its parent is a feature parent (closed as completed) |
| Set Status `Backlog` → `To Do` on a phase child | Every blocker is closed (or closed in this run), the parent is open, the child has no open `needs-decision` or `follow-up`, and its phase's Gate is `auto` |
| Set Status `Blocked` or `Backlog` → `To Do` on a phase child gated on `release` | Same checks as above, and the parent milestone's release date has passed (the day after release day at the earliest) |
| Assign the phase's default owner | Only on a child it just promoted, and only if that child has no assignee |
| Add `claude` | Only on a child it just promoted, and only when that child's owner is `dblanken-yale` |
| Comment on the parent | One comment per promotion, naming the child and its owner |
| Set or clear the board's **Stage** field | Every run, so each board item shows the stage it is in today (see "The Stage field") |
| Add or remove `awaiting-go` | Kept on exactly the gated children waiting on a go, so the board's Gates view can find them. Removed once a child moves on or is held |
| Comment on the brief issue | Once per run |

Lane floor candidates are suggestions in the brief, not writes. The router never assigns them.

The router never closes, relabels, or reassigns anything else, never touches a PR, never starts an agent, and never @-mentions anyone in the brief (it writes handles in backticks so nobody gets a notification storm). Nudges happen in person or in the Monday meeting.

## Monday meeting

Monday is "Exceptions and bets": 30 minutes at most, run from Monday's brief, which opens with an agenda and a count per section. Skip empty sections, and skip the meeting when every section is empty.

Monday is the dev meeting. Communications work (Issue Type `Communications`) goes to the weekly comms meeting with its own board, so the **Monday** view filters to dev Issue Types and the agenda counts leave Communications out. The rest of the brief still lists everything.

| # | Section | Where | What we do |
|---|---|---|---|
| 1 | Status check | **Monday** view, Stage `Status check` | In progress with no activity. Often it is moving and just needs an update; each leaves with an owner and a date |
| 2 | Follow-ups & decisions | **Monday** view, Stage `Follow-up` and `Decision` | Follow-ups first, then decisions that need the room. Each leaves done, decided, or with a new date |
| 3 | Intake | **Monday** view, Stage `Intake` | New `forming` tickets and new tickets with no priority: groom now, park, or decline |
| 4 | Features | The brief (Mondays) | Release-planning weeks only: feature parents by milestone and progress, and which we take on next |
| 5 | Gates | **Monday** view, Stage `Gate` | Phases waiting on a gatekeeper's go (`awaiting-go`) |
| 6 | Lane floors | The brief | Developers under their To Do floor (see "Lane floors"), with candidates to top them up |

### The Stage field

**Stage** is a single-select field on the YaleSites Board that only the router sets. Every run, it gives each board item the stage it is in today and clears it once the item moves on. The **Monday** view shows `has:stage` items, minus Communications, grouped by Stage. When an item is in more than one stage, the first of Gate, Decision, Follow-up, Status check, Intake wins. (Status check was called Stuck until 2026-11-23; the router still reads a board that uses the old name.)

Don't set Stage by hand: the next run overwrites it. Change the label, status, or block that put the item there instead. Items outside the board (PRs in the code repos) never get a Stage, so the router brief remains the full list.

### Holding a ticket until a date

To take a ticket off the Monday view and the brief's lists until later (say, next-release work during a release candidate window), add a line to its body:

```
**Hold until:** 2027-01-04, next-release work, after the 12-01-26 release
```

Until that date the router leaves the ticket out of status checks, owed decisions and follow-ups, intake and the Monday agenda counts, and clears its Stage. The brief lists it under "On hold" with the date and the reason, so nothing disappears silently. On the date it comes back on its own. Edit or delete the line to bring it back sooner. A hold does not stop a phase hand-off or a gate, and it does not change the ticket's status, assignee or milestone.

## Brief

The router posts its brief as a comment on the pinned **Router brief** issue in YaleSites-Internal, every weekday morning. It is yalesites-org/YaleSites-Internal#1987.

### May be unblocked

The brief lists open tickets whose body says "blocked by," "blocked on," "depends on," "waiting on," or "don't start until" next to a YaleSites-Internal ticket that closed after the body was last edited. Each entry shows the closed ticket, its close date, and "as not planned" when it was cancelled. Native blocked-by links on phase children are not here; the router hands those off itself.

It is a list only. The router never changes these tickets and never gives them a Stage. Expect the odd false hit, such as a child-ticket list where the blocker on the line is in another repo. A ticket drops off once someone edits its body. Fix one with the `ticket-sync` skill (yalesites-review plugin), or by editing the body by hand. A backlog audit (such as a weekly `backlog-hygiene` routine, if your team runs one) can cover the wider case: tickets that describe a closed ticket as still open.
