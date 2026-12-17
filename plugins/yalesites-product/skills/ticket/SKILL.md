---
name: ticket
description: "Create and groom GitHub issues for the YaleSites backlog, including scoping multi-ticket epics. Use when creating a new issue, filling out an existing stub ticket, reviewing a ticket for completeness, or preparing issues for an upcoming sprint or grooming session. Also use when the user wants to create an epic, break a large initiative into an epic with child tickets, or describes a body of work spanning multiple tickets, developers, or sprints. Trigger on phrases like 'create an epic', 'epic for X', 'break this into an epic', or 'this is too big for one ticket'. Applies the correct description format, acceptance criteria, priority, size, type, and labels, asks clarifying questions to scope epics properly, and sets the right Issue Type on each kind of epic (Feature or Epic). Also asks which milestone the ticket should ship in (defaulting to the next upcoming feature release), who it should be assigned to, and whether to tag it `claude` so the dev team's Claude agent can pick it up asynchronously. Any ticket with sub-issues is an epic: a feature epic (`Feature:`) chains one stage sub-issue per stage that applies (UX, Design, Development, QA, Docs, Visual regression) so the router skill can hand each one to its owner, and breaks big Dev stages into one-repo pieces; a topic epic (`Epic:`) groups work on one subject with no fixed order. It closes out a finished stage after syncing any scope change to the parent and later phases, and gathers an in-flight feature's loose tickets under one feature epic. Also use to raise or resolve a `needs-decision` or `follow-up` on an issue (e.g. 'flag this for April to follow up', 'this needs a decision from Michael'). When someone other than a groomer files a feature request, it writes a short intake stub labeled `forming` for the PM to groom instead of asking them to make product calls. Cross-references the YaleSites platform knowledge base to catch overlap with existing features before new work is scoped."
---

# YaleSites Ticket Skill

## Overview

This skill helps create well-formed GitHub issues for the YaleSites backlog — both single tickets and multi-ticket epics — and groom existing stub tickets into complete, actionable ones. Every issue should be readable by anyone on the team — content editors, site owners, project managers — regardless of technical background.

**Repositories available for developer context, relevant code, and existing patterns:**
- `yalesites-org/yalesites-project`
- `yalesites-org/component-library-twig`
- `yalesites-org/atomic`

Search these when you need implementation context, but always write the issue description in plain English first. Technical details belong in the acceptance criteria, not the description.

**GitHub write-permission scope:** The GitHub connector can create and comment on issues in `yalesites-org/YaleSites-Internal`, but it cannot write comments to `yalesites-org/yalesites-project` (read-only there — good for searching code and reading PRs, not for posting PR comments). If a task calls for commenting on a `yalesites-project` PR, draft the comment text and hand it to the user to paste in rather than retrying the write.

**GitHub workflow notes:**
- Comments and reviews can only be *added*, never edited in place — there's no tool to revise a comment that's already posted. Post a follow-up comment instead of trying to update one.
- An epic's native GitHub progress bar only reflects open/closed sub-issue state. It has no awareness of custom Project board Status fields (e.g., "Ready for Deployment"), so don't expect it to show a custom workflow stage as complete — that needs to be tracked separately if it matters.
- Some larger reworks run as "the whole epic lives in one PR" — nothing merges until the full scope is done and approved, rather than the usual merge-then-follow-up-tickets model. Confirm which model applies to a given epic before drafting PR review feedback that assumes work will continue after merge.
- If a ticket should go to someone not yet onboarded to GitHub (no handle yet), assign it to the requester as a placeholder rather than leaving it unassigned, and swap in the real assignee once they're set up.
- **Status, Priority, and Risk aren't set through issue creation.** These are GitHub Projects V2 custom fields. Neither the issue-creation tools (`gh issue create`, `mcp__github__create_issue`/`update_issue`) nor labels set them. Only a board write does: use `scripts/set-board-fields.sh`. See "Writing Status, Priority, and Risk to the Board" below.
- **The Project V2 Status field isn't queryable via the REST API either** — `get_issue`/`search_issues`/`list_issues` won't return it. If asked to audit tickets by board status, the closest available proxy is PR review-state labels (`pass code review` / `pass functional review` / `pass design review`, `needs review`, `needs work`) on companion PRs across `yalesites-project`, `atomic`, and `component-library-twig` — not a direct status query.
- **GitHub's native Issue Type field** (Task/Feature/Bug/Epic/Communications/AI; it replaced the `feature`/`bug`/`task`/`epic` type labels, retired 2026-10-28) **is** settable from the CLI, and should be set on every ticket. It is not a Project v2 field, so `gh project item-edit` cannot touch it, and `mcp__github__create_issue`/`update_issue` do not expose it either. Use the `updateIssue` GraphQL mutation, which takes an `issueTypeId`:

  ```bash
  # 1. list the org's types and their ids (ids are stable; look them up once)
  gh api graphql -f query='query{organization(login:"yalesites-org"){issueTypes(first:20){nodes{id name}}}}'

  # 2. get the issue's NODE id (not its number)
  ID=$(gh api graphql -f query='query{repository(owner:"yalesites-org",name:"YaleSites-Internal"){issue(number:1583){id}}}' --jq '.data.repository.issue.id')

  # 3. set the type
  gh api graphql -f query='mutation($id:ID!,$t:ID!){updateIssue(input:{id:$id,issueTypeId:$t}){issue{number issueType{name}}}}' -F id="$ID" -F t="<type-id>"
  ```

  Type ids as of 2026-08-20: Task `IT_kwDOA_XQ-s4Av2Na`, Bug `IT_kwDOA_XQ-s4Av2Nd`, Feature `IT_kwDOA_XQ-s4Av2Nf`, Vendor/Supported Builds `IT_kwDOA_XQ-s4BtnpX`, Communications `IT_kwDOA_XQ-s4BwK1h`, AI `IT_kwDOA_XQ-s4BwLHQ`, Epic `IT_kwDOA_XQ-s4CE0Px`. Re-run step 1 rather than trusting this list if a type looks missing.

  This note previously said Issue Type had to be set manually in the UI. That was wrong, and it meant tickets created through this skill were shipping with no Type set at all.
- **Sub-issue linking may not be automatic.** A `- [ ] #XXXX` checklist reference in an issue body creates a backlink, but don't assume it always registers as a tracked GitHub sub-issue (the mechanism that drives the parent's progress bar) — if the epic's progress bar isn't reflecting a child ticket, check whether it needs to be linked explicitly via "Add sub-issue" in the GitHub UI.
- Before recommending a ticket as "available" for pickup (by a person or an unmoderated agent), check more than the absence of an assignment label — confirm there's no assignee set and no `forming` label or In progress status on it. A ticket can look open on one signal and still be actively claimed.
- **Also check for merged PRs, not just open ones, before recommending a ticket as available.** A `claude`-tagged or open-looking ticket can already be done — the PR merged but the issue was never closed (the team's PR body format isn't a GitHub-recognized closing keyword, so merges don't auto-close issues). A backlog sweep that only checks for *open* PRs will hand out already-finished work. Cross-reference against merged PR activity in the relevant repo(s) before calling a batch of tickets "ready."
- Don't close a ticket as stale or duplicate without first checking whether it has a live, unmerged PR against it — closing out from under active work is an easy mistake during a backlog sweep.
- **Cross-repo issue/PR references need the full `owner/repo#number` form.** A bare `#1299` in an issue body always resolves to that number *in the current repo*, even if the surrounding text names a different repo. Linking a `yalesites-project` PR from a `YaleSites-Internal` issue with just `#1299` will silently link to YaleSites-Internal's own issue #1299 instead. Always write the full cross-repo reference (e.g. `yalesites-org/yalesites-project#1299`) when linking across repos.

---

## Who's Filing: Intake or Full Grooming

**Check this first, before any other step.** Grooming means product calls (priority, scope, phases, milestone, who builds it), and those belong to the groomers listed in `references/routing.md` under "Intake." Find out who is running the skill:

```bash
gh api user --jq .login
```

- **A groomer** (`miketullo95` for anything; `dblanken-yale` for dev-only work): use the full flow in the rest of this skill.
- **Anyone else, filing a feature request or enhancement:** write an **intake stub** (below) and stop. Don't ask about phases, Priority, Risk, milestone, assignee, or `claude`. Those aren't their calls, and asking makes filing feel like a test.
- **Anyone else, filing a bug or comms, docs, or training work:** use the full flow, but skip the Priority question and leave Priority unset. Say in your summary that a groomer will set it.

If the request is unclear about which kind it is, ask the filer one plain question ("Is this something broken, or something new you'd like it to do?"), not a field.

### The intake stub

Ask the filer only what they know, in one `AskUserQuestion` call or from what they've already said:

- What was asked for, in the requester's own words if possible
- Who asked (name and office or site), and where it came from (ServiceNow ticket number, office hours date, email, meeting)
- Why it matters to them, and how many people it affects if they know
- Links or screenshots (use `github-screenshots` for images)

Then run the **Platform Fit Check** (Step 1 below only). If the feature already exists, tell the filer right away; they may be able to answer the requester today. Put the finding in the stub.

Write it like this:

```markdown
**TL;DR:** [Requester] asked for [one plain sentence]. Filed for grooming.

## The request
[What they asked for, in their words. Why it matters to them.]

## Where it came from
**Requester:** [name, office or site]   **Source:** [ServiceNow INC/RITM number, office hours YYYY-MM-DD, email]
**Filed by:** @[filer]

## Platform fit
[Already exists / extends X / new. One or two lines.]

<!-- yalesites:agent
surface: ticket
kind: intake-stub
source: [servicenow|office-hours|email|meeting|other]
-->
```

Create it with title `Feature Request: <what they want>`, Issue Type `Feature`, label `forming`, board Status `Backlog`, and nothing else (no Priority, Risk, milestone, assignee, or `claude`). Read back the type, label, and Status. Then tell the filer: "Filed as #N. Michael will groom it; you'll see it move when he does."

### Grooming a `forming` ticket

When a groomer grooms a `forming` ticket, run the full flow on it (see "Grooming Existing Stub Tickets"). Keep the request, source, and filer sections as they are. A feature becomes a feature epic: retitle it `Feature: <name>` and add its stages (see "Feature epics"). Remove `forming` as the last step, once every field is written and read back.

---

## Clarify Missing Fields Before Starting

Before doing any grooming or drafting work on a **single ticket** (as a groomer; see "Who's Filing" above), check whether the user's prompt covered **Status**, **Priority**, **Risk**, **Milestone**, **Assignee**, and whether they want the **`claude` label**. Ask about anything they haven't already answered, using the `AskUserQuestion` tool.

**Batch them, but mind the caps.** `AskUserQuestion` allows at most **4 questions per call** and at most **4 options per question**. Both are hard validation, so a call asking six questions is rejected outright and the user sees nothing. Six unanswered fields therefore go in two calls:

1. **Board fields:** Status, Priority, Risk, Milestone.
2. **Routing:** Assignee, and the `claude` label.

Two calls instead of six round trips. Drop whatever the user already answered, and if four or fewer are left, ask in one call.

The option cap bites just as easily: Status has six valid values and the assignee table below lists nine handles. Offer the few most likely for this ticket and let the user take **Other**, which `AskUserQuestion` supplies on its own. Never list every valid value as an option just because it is valid.

Do not guess or default these values silently. Status and Priority decide how the ticket is sequenced on the project board, Risk decides how carefully it's built and reviewed; Milestone decides which release it ships in; Assignee and the `claude` label decide who (or what) actually picks it up.

### Status (project board column)

Valid options, exactly as configured on the YaleSites Board, in board order. **Match this capitalization exactly** — these strings get passed straight to `gh project item-edit`, and several are not title-cased. This is a convenience copy; `references/board-status.md` is canonical and wins if they ever disagree.

| Status | Meaning |
|--------|---------|
| `Backlog` | This item hasn't been started |
| `To Do` | This is ready to be picked up |
| `Blocked` | Work is blocked and cannot move forward |
| `In progress` | This is actively being worked on |
| `In review` | This item is in review |
| `Done` | Review is finished and the work is merged: to `develop`, to the release staging branch (`after-2260` and its successors), to an epic branch, or a hotfix to `master`. For a docs ticket, its draft is approved and staged on yalesites.yale.edu. Stays open until the release ships |

`Done` does not mean closed. A ticket moves to `Done` when its work merges (for a docs ticket, when its approved draft is staged), and stays open until `release-prep` Phase 7 confirms the release shipped and closes it. **Feature phase children are the exception:** they close as soon as they are done, because closing is what hands off the next phase (see "Finishing a phase" below). Milestones, not a board status, say which release the work ships in.

If not specified, ask: *"What status should this ticket be set to on the project board?"* Six valid values against a 4-option cap, so offer the four that actually fit the ticket's shape, usually `Backlog`, `To Do`, and whichever in-flight state applies. **Other** covers the rest.

If the board's options ever change, re-check them rather than trusting this list:

```bash
gh project field-list 6 --owner yalesites-org
```

### Priority

Valid options: `Hotfix` · `High` · `Medium` · `Low`

If not specified, ask: *"What priority should this be — Hotfix, High, Medium, or Low?"*

If the answer is Hotfix, the title needs the `Hotfix:` prefix stacked in front of its type prefix. See "Title" below.

### Risk

Valid options: `Low` · `Medium` · `High`

If not specified, ask: *"What risk level is this: Low, Medium, or High?"* Lead with your own read from the definitions in "4. Risk" below. Size was retired on 2026-10-28; don't ask for it or set it.

### Milestone

Every ticket should land in a milestone. Ask which one, and **lead with the next upcoming feature release** as the recommended answer: the open milestone whose title is a dated release and whose due date is the soonest one still ahead of today.

"Dated release" means `MM-DD-YY <anything> Release`, not `MM-DD-YY Feature Release` specifically. Non-feature releases use the same shape, as `07-07-26 Drupal 10.6 Release` does, and matching only on "Feature" would skip it and schedule an upgrade ticket a release late. Match on the leading date and the trailing `Release` instead. (Milestone #1 is `11-24-2025 Feature Release`, with a four-digit year. It is closed and in the past, so it cannot win this sort, but allow for both year formats if you ever reuse the pattern for a broader sweep.)

Read the live list rather than working from memory, because the dates move and releases close:

```bash
gh api repos/yalesites-org/YaleSites-Internal/milestones --paginate \
  -q '.[] | "\(.number)\t\(.title)\tdue=\(.due_on)\topen=\(.open_issues)"'
```

Three kinds of milestone show up in that list, and only the first is ever a valid default:

| Kind | Examples | When it's right |
|------|----------|-----------------|
| **Dated release** | `12-08-26 Feature Release`, `07-07-26 Drupal 10.6 Release` | The normal case. This is what "next upcoming release" means. |
| **Initiative** | `Views Block Rework`, `Drupal AI Migration` | Only when the ticket is a child of that epic or initiative. Don't pick one just because it happens to be open. |
| **Hotfix** | `10-14-26 Hotfix` | Only for a `Hotfix`-priority ticket. See "Hotfix tickets" below. |
| **Catch-all bucket** | `Ready For Work`, `Backlog` | The work is real but genuinely unscheduled. These carry sentinel due dates far in the future (2030), so they'll never win a soonest-due-date sort. Don't let one become the default by accident. |

Two traps when working out which release is "next":

- **A due date that has already passed, or is today, is not upcoming.** The current release milestone stays open through and past its due date while the release ships and late fixes land, so the smallest due date in the list is often the one that's already going out the door. Sort only on due dates still ahead of today.
- **Don't drop new feature work into a release that's already in its RC window.** Once RC testing has started, only fixes for that release belong in it; new feature work goes to the release after. If you can't tell whether a release is locked, ask instead of assuming.

If not specified, ask: *"What milestone should this go in?"* Offer the next upcoming feature release first as the recommendation, with the current in-flight release and "no milestone for now" as the alternatives.

**Hotfix tickets.** A `Hotfix`-priority ticket still gets a milestone: the open `MM-DD-YY Hotfix` milestone for the hotfix it ships in. Agents will pick up a Hotfix with no milestone (see "Priority and the agent pickup order" in `references/routing.md`), but that is a fallback, not the plan. List open milestones whose title ends in `Hotfix`:

- **One or more open:** recommend the soonest, with "no milestone for now" as the alternative.
- **None open:** ask *"There's no open hotfix milestone. Do you want to create one for the upcoming hotfix?"* If yes, ask the hotfix date, then create `MM-DD-YY Hotfix` with its due date one week after the hotfix date at `T12:00:00Z`, matching the release milestones' hotfix buffer:

  ```bash
  gh api repos/yalesites-org/YaleSites-Internal/milestones -X POST \
    -f title="MM-DD-YY Hotfix" -f due_on="YYYY-MM-DDT12:00:00Z"
  ```

  If no, leave the milestone empty and say the ticket is unscheduled until someone picks a hotfix date.

For a **topic epic**, the milestone is a scoping decision rather than a routine field, and the epic's own clarifying questions already cover it (Step 1 under "Topic epics": YaleSites epics ship as a single unit in one milestone). Don't ask for it twice.

### Assignee

Always ask whether the ticket should go to someone, rather than creating it unassigned by default. An unassigned ticket is easy to lose in the backlog.

Ask: *"Who should this be assigned to?"*

**Offer at most four options**, per the cap above: the three handles most likely for this ticket's shape, chosen with the routing habits below, plus **"leave it unassigned for now."** The table is routing reference, not the option list. **Other** covers anyone else, and the `gh api` fallback below covers spelling.

| Handle | Who | Usually gets |
|--------|-----|--------------|
| `dblanken-yale` | David Blankenship, lead developer (Yale) | Development work. The default for anything that needs code written. |
| `vinmassaro` | Vincent Massaro, senior developer (Yale) | CI/CD and Drupal version upgrades: build and deploy pipelines, Pantheon workflow, core and contrib major-version updates. |
| `laura-johnson` | Laura Johnson, Four Kitchens | Development work. Four Kitchens is our outside dev partner, so weigh in-house capacity before routing here by default. |
| `atiddei` | April | UX work: flows, interface design, research-driven changes. |
| `ntay90` | Nick Taylor | Accessibility. Anything needing WCAG 2.1 AA validation or an a11y review. |
| `alyssadechiaro` | Alyssa DeChiaro | Events and Localist: channels, imports, event content and display. |
| `chrissuquie` | Chris Suquilanda | Communications workstream (release emails, training emails, office hours, yalesites.yale.edu content), and a lot of feature requests and bug reports, since he works the ServiceNow queue. |
| `rachel-is-at-yale` | Rachel | Same shape as Chris: support intake off the ServiceNow queue, so a lot of feature requests and bug reports, plus mailing list and support-page work. |
| `miketullo95` | Mike Tullo, Product Manager | PM-owned tickets, release coordination, ticket grooming follow-ups. |

Three routing habits worth keeping:

- **Accessibility is easy to leave unrouted.** If a ticket carries an accessibility acceptance criterion or the `accessibility` label and nobody is named, suggest `ntay90`.
- **Upgrade and pipeline work has its own owner.** If a ticket is a Drupal core or contrib major-version upgrade, a PHP version bump, or a change to CI, build, or deploy tooling, suggest `vinmassaro` rather than routing it to general development.
- **A ticket that came in through ServiceNow usually stays with whoever filed it.** `Feature Request:` and `Bug:` tickets often originate with Chris or Rachel working the support queue. If the user is grooming one of theirs, keep them on it rather than reassigning, since they hold the reporter context and will be the one closing the loop with the requester.

Keep **"leave it unassigned for now"** as one of the four. That is a legitimate answer while grooming a backlog, and it is better than parking the ticket on someone who isn't going to do it.

If the handle you want isn't one of these, pull the current list rather than guessing at spelling:

```bash
gh api repos/yalesites-org/YaleSites-Internal/assignees --jq '.[].login'
```

If the ticket belongs to someone who isn't on GitHub yet, assign it to the requester as a placeholder (see the workflow notes above) and say that's what you did.

### Claude pickup (the `claude` label)

The `claude` label is defined on the repo as *"tickets that are fully groomed and can be taken from a claude agent to be worked on asynchronously."* Applying it puts the ticket in the pool the dev team's Claude agent pulls work from, so it is an actual handoff, not a category tag.

Always ask before applying it: *"Do you want to tag this `claude`, so the dev team's Claude agent can pick it up and work it asynchronously?"*

Two things have to be true before it goes on:

- **The ticket is genuinely groomed.** Description, a complete Acceptance Criteria list, Priority, Risk, Type, and a milestone all present (agents never pick up a ticket with no milestone, except a `Hotfix`; a Hotfix still gets its hotfix milestone, see "Milestone" above), and specific enough that an agent with no other context could implement it and know when it's done. If the ticket is still a stub, say so and offer to finish grooming it first instead of tagging it as-is.
- **A new embed provider has its approval.** See "New embed providers" in `references/routing.md`. A Priority or milestone is not an approval.
- **Nothing in it is waiting on a human decision.** An open design question, an unresolved debate preserved as an acceptance-criteria item (see "Acceptance Criteria" below), a "conflicts with platform direction" flag from Step 3, or work gated on a spike should not go into the async pool.

On epics, the label belongs on individual child tickets, never the parent. The parent is a container, not a unit of work.

Assignee and `claude` are independent: a ticket can be both assigned to a person and tagged for agent pickup, so ask both questions rather than treating one as the answer to the other.

Once the values are confirmed, proceed with grooming.

**Note:** if the request is actually topic-epic-shaped (see "Topic epics" below), don't apply Status/Priority/Risk to the parent epic ticket the same way: those apply to each child ticket individually. Use the epic's own clarifying-question flow instead.

---

## Writing Status, Priority, and Risk to the Board

Once the issue exists and Status/Priority/Risk are confirmed, write them to the **YaleSites Board** project (`yalesites-org`, project number `6`) with the `gh` CLI. This is the only supported path. **Never apply `status:*`, `priority:*`, or `size:*` labels as a substitute.** The label-sync workflow does not match them, so they leave the board field empty while looking like they worked. `references/board-status.md` has the history.

**`gh` CLI** writes the Project v2 fields directly.

1. Check it's usable before relying on it: `gh auth status`. `gh` needs to be installed, authenticated, and its token needs the `project` scope specifically — `read:project` alone can read the board but can't write to it. If any of that isn't true, don't troubleshoot the user's `gh` setup mid-task. Go to "No `gh`" below.
2. Put the issue on the board and set every field in one go with `scripts/set-board-fields.sh`. It adds the issue if it isn't there yet, writes all the fields in a single call, and prints what the board now says:
   ```bash
   scripts/set-board-fields.sh <issue-number> Status="To Do" Priority=High Risk=Medium
   ```
   Use the exact option text from the "Clarify Missing Fields" section above, including its capitalization. The script refuses a value that isn't an option, and several Status options are not title-cased (`In progress`, `In review`). Add `-R owner/repo` for an issue outside YaleSites-Internal.
3. **Don't use `gh project item-edit --url` for this.** On a board this size, each call looks the item up again and is expensive. A batch of tickets (a feature with its phases, a set of sub-issues) trips GitHub's per-minute limit partway through and leaves tickets half set. The script makes about four cheap calls per ticket. For the other writes, prefer REST: `gh api -X PATCH repos/<repo>/issues/<n> -f type=Task` sets the Issue Type, and the sub-issue and blocked-by calls in "Wiring" are REST already.
4. If the script fails for any reason (auth, scope, a renamed option, a rate limit), don't loop on it. Go to "No `gh`" below, or wait a few minutes if the error says the rate limit was hit.
5. **Read it back.** After every field, milestone, assignee, and Issue Type write, confirm them in one query (the read-back query is in `references/board-status.md`, step 3 of "Writing a field"). A command that returned no error is not proof. Fix anything missing before reporting the ticket as done, and name which field it was.

**No `gh`:** create the issue through whatever works, then give the user the exact values to set on the board by hand (`Status: Backlog, Priority: Medium, Risk: Low`) with the issue link. Don't report the ticket as complete until they confirm. Mention `gh auth refresh -h github.com -s project,repo,read:org,workflow,gist` once as the durable fix (`gh auth login -h github.com -s project,repo,read:org,workflow,gist` only on a new machine or a revoked token; plain `gh auth login` resets the scopes and drops `project`). `/yalesites-product:onboard` walks them through it.

### Writing the milestone, assignee, and `claude` label

None of these three is a Project v2 field, so none of them needs `gh project item-edit`. All three live on the issue itself:

```bash
gh issue edit <number> --repo yalesites-org/YaleSites-Internal --milestone "12-08-26 Feature Release"
gh issue edit <number> --repo yalesites-org/YaleSites-Internal --add-assignee dblanken-yale
gh issue edit <number> --repo yalesites-org/YaleSites-Internal --add-label claude
```

`gh issue edit --milestone` takes the milestone's **title**, matched exactly. `mcp__github__create_issue`/`update_issue` take the milestone's **number** instead, so grab it from the `gh api .../milestones` listing above rather than passing the title.

All three can also be set at creation time via `mcp__github__create_issue` (`milestone`, `assignees`, `labels`), or after the fact with `mcp__github__update_issue`. If you use `update_issue`, remember it replaces the whole label array: fetch the issue's current labels first and send the complete list, or you'll silently drop the ones already on it.

For the full board reference — reading current values, the `project` scope requirement, which skill owns which lifecycle transition, and the known gaps — see `references/board-status.md`. **Only set the fields this skill is responsible for (the ones the user confirmed at creation/grooming time). Don't advance a ticket through the workflow as a side effect of grooming it.**

---

## Platform Fit Check (Do This First)

Before drafting or grooming any ticket — including each child ticket inside an epic — cross-reference the request against the YaleSites platform knowledge base. This catches overlap, suggests extensions over net-new work, and surfaces documentation implications early.

### Step 1: Check what already exists

Load the relevant yalesites skill references and ask:

- **Does a similar block, component, or content type already exist?**
  Check `blocks-reference.md` and `paragraphs-reference.md`. If the request is for something like "a new way to display a list of items," check whether an existing block (e.g., Collection, Custom Card Collection) already does this or could be extended.

- **Does an existing content type already support this use case?**
  Check `content-types-reference.md`. If the request adds a field or behavior to Pages, Posts, Events, etc., confirm whether the field already exists or if this is genuinely additive.

- **Does an existing setting or configuration option already cover this?**
  Check `settings-reference.md`. Some "feature requests" are already available but undiscovered by the requester.

- **Are there existing Views or display modes that could be repurposed?**
  Check `views-reference.md`.

### Step 1b: Check who the change affects

**Do this for any ticket that changes what users see or do** — features, UX changes, editorial workflow changes, and bugs that affect an editor-facing behavior. Skip it for purely internal work (dependency bumps, CI, refactors with no user-visible surface) and say you're skipping it rather than silently omitting it.

Load the `yalesites-ux-research` skill and answer three questions in the ticket:

1. **Which archetype(s) does this affect?** Name them explicitly. The six are Multi-Site Manager, Part-Time Owner, The Maintainer, Transitioning Team, New Recruit, and Solo Starter.
2. **Does it map to a known pain point?** Check the pain point table. A request matching a high-count pain point (confusing terminology at 67%, misleading search results at 61%, poor UI discoverability at 56%) carries real evidence behind it, and the ticket should say so.
3. **Does it put a current delight at risk?** Check the delights table before scoping anything that changes learning resources, the Views GUI, release communications, or brand-compliant output.

Two traps worth naming, both from the 2026 research:

- **Don't "simplify" for the Part-Time Owner.** They are time-poor, not skill-poor. Reducing steps helps them; removing capability doesn't.
- **New-user cost is the usual hidden cost.** The five most-cited pain points all land hardest on Solo Starter and New Recruit. If a change adds a new term, setting, or interface surface, say what it costs those two archetypes even when it's aimed at someone else.

Where this lands in the ticket: name the affected archetypes and the reasoning in the collapsed **Background and analysis** block (see "How this reads on GitHub" above), and turn archetype-specific expectations into **acceptance criteria** (for example, "labels should be understandable to a New Recruit with no YaleSites training"), which stay visible. Don't paste archetype summaries in wholesale.

### Step 1c: Check how much it's actually used

**Do this when the ticket names a specific block, section layout, or sitewide setting.** Skip it (silently) for everything else: usage data on a ticket that isn't about a measurable feature is noise.

Use the `yalesites-portfolio` skill if it is available (it ships in the separate `yalesites` plugin; if it is not installed, skip this step silently and don't estimate usage numbers). Pull two things:

1. **One line of adoption data** for the collapsed Background and analysis block, with the crawl vintage: e.g. "Facts and Figures: used on 12.8% of crawled sites (38 of 296 sites, 226 instances) as of the 2026-10 portfolio crawl." This grounds the priority conversation: a change to a 70%-adoption block and one to a 5% block are different risks and different wins.
2. **For breaking or behavior-changing work** (template changes, update hooks, config migrations): name 2-3 of the heaviest-usage sites from the block's `Top sites` line in its `references/block-usage.md`. In the acceptance criteria they are reference sites, not QA targets: a yalesites-project multidev carries one site's content, so write "recreate the Facts and Figures band onha uses on the multidev and verify X there", not "verify on onha". The live sites show current behavior and the content shape to copy; the change is tested on the multidev.

Keep it to those two. Never paste usage tables into a ticket.

### Step 2: Determine the scope recommendation

Based on the platform check, classify the ticket as one of:

| Classification | What it means | Action |
|---------------|---------------|--------|
| **Extend existing** | A current block/component/type already handles the core need; this request adds an option, field, or variant | Note the existing feature in the ticket description; scope the work as an enhancement to that feature |
| **New, distinct feature** | Nothing on the platform does this; the request is genuinely additive | Proceed as a new feature ticket |
| **Already exists** | The request is already supported on the platform | Flag this in the ticket; note where the feature lives and consider closing as "works as intended" or converting to a docs/training ticket |
| **Conflicts with platform direction** | The request would add complexity that cuts against platform constraints or brand consistency goals | Flag the concern in the ticket; surface it for PM discussion before scoping |

### Step 3: Surface the findings in the ticket

Incorporate the platform check findings into the ticket. The full write-up goes in the collapsed **Background and analysis** block, but these three cases also get a short visible note right under the TL;DR, because they change whether or how the ticket should be scoped:

- **If extending existing:** The description should name the existing feature ("This adds a new layout option to the existing Action Banner block…"). The acceptance criteria should note which existing docs need updating rather than pointing to new docs.
- **If already exists:** Short note under the TL;DR ("Note: this functionality may already exist via [X]. Recommend confirming before scoping.").
- **If conflicts:** Short note under the TL;DR flagging the concern for the PM to review before development is assigned.

---

## Issue Format

Every issue needs a clear title, a TL;DR line, then these six fields, in this order.

### How this reads on GitHub

An issue is opened and skimmed by people across the team, most of them non-technical. Compose the body per two files in `references/`: `github-communication-format.md` for the structure, and `github-writing.md` for the words. Read both before drafting.

`github-writing.md` is where the plain-language rules live: 20-word acceptance criteria, 25-word descriptive sentences, active voice, the word-swap table, and a 400-word budget on the visible layer of a ticket. The short version is that depth is free once it is collapsed, and the visible layer has to earn every word.

- **First line of the body is a TL;DR** — one or two plain-language sentences saying what the work is and why it matters. No Drupal jargon. This is the part everyone actually reads.
- **Keep visible:** the TL;DR, the Description, and the full Acceptance Criteria. Developers and QA work straight from the Acceptance Criteria, so it never gets collapsed.
- **Collapse into a named `<details>` block** (for example `<summary><b>Background and analysis</b></summary>`): the Platform Fit Check write-up, the archetype and UX-research reasoning from Step 1b, implementation context pulled from the repos, and links to prior art. The *conclusions* that change the work still surface in the Description and Acceptance Criteria; the supporting analysis sits in the collapsed block.
- One exception stays visible: an "already exists" or "conflicts with platform direction" flag from Step 3 (see below) goes as a short note directly under the TL;DR, not inside the collapsed block, because it gates whether the ticket should be scoped at all.
- **Close with a `<!-- yalesites:agent -->` block** carrying the refs the next agent would otherwise re-derive: related issue and PR numbers, the epic or child links, and the platform-fit verdict as a flag. It is invisible on the rendered page. See the machine-only block section of `github-communication-format.md` for the rules, including what must never go in it.

**Check the draft before posting:**

```bash
python3 scripts/check-github-text.py draft.md --surface ticket
```

It flags em dashes, over-length criteria, banned words, a missing or bloated TL;DR, `<details>` blocks that will not render, and anything unsafe in the machine block. Findings are candidates, not verdicts: fix what is real, and say so if you are overriding one.

**Screenshots:** when a screenshot belongs on a YaleSites-Internal ticket or comment (a punch list, a bug repro, an image the user pasted into chat), use the `github-screenshots` skill instead of asking the user to drag it in. It prints an `<img>` tag to put in the body. It refuses public repos, where the image would show as broken.

---

### Title

The title is what shows up in board views, search results, and notification emails — it needs to tell someone what the work is without opening the issue. Write (or rewrite) the title so it names the specific thing being built, fixed, or requested, not a vague category. "Fix embed bug" tells nobody anything; "RC: Embed block: missing title attribute on Bluesky, Instagram, and event map embeds" tells the reader exactly what's broken and where.

When grooming an existing stub ticket, check the title along with the other fields — a placeholder or overly generic title ("Bug in Layout Builder", "Update embeds") should be rewritten to reflect what the description actually says once it's filled in. If rewriting a title would change what the issue appears to be about (e.g., the original title implies a different bug than what's described), flag that for the user rather than silently reinterpreting.

**Common title prefixes.** The backlog uses a set of recurring prefixes that make similar tickets easy to spot and filter on. Apply one if it fits; don't force one onto a ticket that doesn't match any of these patterns — a plain, descriptive title is better than a mismatched prefix.

| Prefix | When to use |
|--------|-------------|
| `Hotfix:` | A ticket set to **Hotfix** priority. Unlike the others, this one stacks in front of the type prefix rather than replacing it, so a hotfix bug reads `Hotfix: Bug: <what's broken>`. See the stacking note below the table. |
| `RC:` | A bug found during release-candidate testing, before the release ships. Use when the prompt says something like "make an RC ticket" or references RC/QA testing. (Occasionally numbered — `RC2:`, `RC3:` — for issues found in a later regression pass on the same release.) |
| `Epic:` | A topic epic: the parent of work that shares a subject with no fixed order. See "Topic epics" below. |
| `Feature:` | A feature epic: the parent of a feature's stage tickets. See "Feature epics" below. |
| `Bug:` | A defect found outside of RC testing (reported by an editor, caught in normal use, etc.). |
| `Embed:` | New or changed support for a specific embeddable content type (calendars, maps, social posts). |
| `Embed Request:` | An intake ticket for a new embed type someone has asked for but that isn't scoped/dev-ready yet. |
| `Feature Request:` | A new-functionality ask, typically as raised by a stakeholder, before it's fully scoped. |
| `UX Research:` / `UX Discovery:` / `UX Evaluation:` | Research-workstream tickets — study prep, participant outreach, interview scheduling, evaluating an existing flow. |
| `Design:` | A visual/design deliverable with no dev work implied (mockups, icon sets, etc.). |
| `Web:` | Work on the yalesites.yale.edu marketing/content site itself, not the platform. |
| `Docs:` | A documentation-only ticket. |
| `Migration Tool:` | Work on content migration tooling (CSV import/export, etc.). |
| `Community Spotlight:` | A specific Community Spotlight content ticket. |
| `YS-Email:` | YaleSites training or release email tickets. |

**New embed providers need Michael's approval.** Any `Embed:` or `Embed Request:` ticket, or child of the Embed Requests epic (yalesites-org/YaleSites-Internal#1373), gets a `needs-decision` for `miketullo95` asking whether to add the provider, unless the ticket's Issue Type is Bug (a bug on an embed that already ships) or the ticket already has his `## Decision: approved` comment. Until it does, don't assign it or tag it `claude`, even if the user asks: say why and offer to raise the decision instead. The rule and the approval format are in `references/routing.md` ("New embed providers").

**`Hotfix:` stacks; the rest don't.** Every other prefix in the table is one-per-ticket. `Hotfix:` is the exception: it goes in front of whatever prefix the ticket already earned, so you get `Hotfix: Bug: ...` or `Hotfix: View: ...`. This matters because Priority is a Projects v2 field, which means it doesn't appear in search results, notification emails, or most board views. The title prefix is the only place the urgency is visible to someone skimming. Whenever Priority comes back as Hotfix, prepend it. Reference examples: YaleSites-Internal #1729, #1730, #1732, #1381.

**Topic epic child tickets** follow a related but distinct pattern (feature epic stages and Dev pieces have their own title forms, in "Feature epics"): they're prefixed with a short form of their epic's name rather than one of the prefixes above, so they group together visually in the backlog (e.g., `Views Block Rework: Authoring Form UX/UI Audit`, `Publications: Teaser Display`, `Wave 3: Interactive molecules`). When scoping child tickets for a new epic, pick one short, consistent name and apply it to every child ticket: see "Creating an Epic" below.

---

### TL;DR (first line of the body)

One or two sentences, plain language, leading with what the work is and why it matters. Write it last, once the Description and Acceptance Criteria are settled. Example: *"Editors can't set alt text on gallery images, so galleries fail accessibility review. This adds an alt-text field to each gallery item."* Keep it above the Description; it is the only part guaranteed to be read.

### 1. Description

Briefly describe the feature, bug, or improvement in plain language. Avoid developer jargon. Focus on **what it is** and **why it matters** to the user or platform. Anyone on the team, regardless of technical background, should be able to read this and understand the work.

---

### 2. Acceptance Criteria

A single bulleted list of everything required to close the issue. Cover all relevant angles:

- Developer tasks and technical requirements
- UX considerations (field labels, design option names, UI behavior). Where Step 1b identified an affected archetype, write the expectation as a testable criterion rather than a general aspiration — "a New Recruit can complete this without asking a teammate" is checkable, "should be intuitive" isn't.
- Accessibility: flag anything that needs WCAG 2.1 AA validation for the accessibility engineer
- Documentation: note if any existing docs need updating or new docs need to be created
- Spikes and ADRs: when the deliverable is an ADR (architecture decision record), add the criterion that it lands in `yalesites-org/YaleSites-Internal` under `docs/adr/{issue-number}-{short-description}.md`, not in a product repo. This applies to a standalone spike ticket as much as to the first child of an epic, so the dev or their agent does not default to the repo the code lives in. The full convention is the `yalesites` skill's `references/adr-conventions.md`.

If an existing ticket has an unresolved internal debate (e.g., a past comment thread arguing both sides of a design question), don't resolve it unilaterally while grooming — preserve it as an explicit open acceptance-criteria item so it gets a real decision rather than getting silently closed over. Also raise it as a `needs-decision` with its block (see "Raising a Decision or a Follow-up" below), so it shows up in the decider's queue instead of waiting for someone to reread the ticket.

**Visreg site page tickets** (anything that adds or changes pages on the visreg site, `/blocks-for-visreg`) can't be worked until the feature they cover is live. Put the ticket in the **next** release milestone after the feature's, set its Status to `Blocked`, and add a line saying which release it waits for. When it is a phase child, use the `visreg-site` phase so the router releases it. Storybook visreg stories are different: they are code that ships with the feature, so they take the feature's milestone like any other ticket.

**Documentation tickets for features that haven't shipped yet:** these can still be marked `To Do` so the doc can be drafted and staged in parallel with development: mark the ticket as blocked by the feature ticket, and add an explicit acceptance criterion not to publish until the feature ships. Under a feature epic the Docs stage ticket is the exception: it starts in `Backlog` and waits for its gatekeeper's go once the stage before it (usually QA) closes (see the Gate column in `references/routing.md`, and "Feature epics" below).

---

### 3. Priority

Choose one based on user and platform impact. Priority says what goes first, not when: the milestone says when. Agents pick up work in Priority order within a milestone (see "Priority and the agent pickup order" in `references/routing.md`), so don't raise a ticket's Priority to pull it into a release. Give it the right milestone instead.

| Priority | When to use |
|----------|-------------|
| **Hotfix** | Critical issue breaking core functionality or accessibility. Jumps ahead of every milestone and ships on its own. Also prepend the `Hotfix:` title prefix (see "Title" above). |
| **High** | Significantly impacts user experience or blocks key workflows. First in its milestone. |
| **Medium** | Improves platform usability or addresses moderate user pain points. |
| **Low** | Nice-to-have enhancement with minimal user impact. Last in its milestone. |

---

### 4. Risk

How much could go wrong, and how hard it is to undo. Risk sets how carefully the work is built and reviewed, and breaks ties in the agent pickup order. It replaced Size on 2026-10-28; don't estimate effort.

| Risk | Means | What it triggers |
|------|-------|------------------|
| **Low** | Bounded, existing patterns, easy rollback | The normal gate and pre-review, one quick human look |
| **Medium** | Shared components, config, update hooks, editor-facing UI | A plan comment before building, functional and design review |
| **High** | New data, auth, migrations, irreversible, or cross-repo | A spike or ADR first, Dave on code, Michael on product, visual regression, Vincent on deploy |

If unsure between two levels, pick the higher one.

---

### 5. Type

Choose one:

| Type | When to use |
|------|------------|
| **AI** | Work related to the Beacon AI chatbot |
| **Bug** | An unexpected problem or behavior |
| **Communications** | Work that falls under the Communications workstream. Includes documentation written for the public yalesites.yale.edu site (user guide pages, resource pages, release documentation), even when the title carries the `Docs:` prefix. A `Docs:` prefix does not imply Task. |
| **Feature** | A request, idea, or new functionality |
| **Task** | A specific piece of work |
| **Vendor/Supported Builds** | Websites being built by vendors or supported by the YaleSites team |

---

### 6. Labels

Labels describe the work, not its type: the native Issue Type covers that, so never add a type label (`bug`, `feature`, `task`, `epic`, `communications`). Apply:

- **At most one workstream:** `design-system` (components, Storybook, themes, tokens), `platform` (Drupal features, views, embeds, forms, config), `ai` (Beacon and AI features), `devops`, `docs-comms` (docs, release notes, comms), or `migration`.
- **Any flags that fit:** `accessibility`, `tech-debt`, `feedback`, `non-testable`.

The old area labels (`component-library`, `color-system`, `views-blocks`, `embeds`, and the rest) and requester tags (`opac`) were retired on 2026-10-28. Don't recreate them.

`claude` is a workflow label, not a descriptive one. It only goes on when the user has explicitly confirmed it and the ticket clears the bar in "Claude pickup" above. Never add it as part of a routine "apply all relevant labels" sweep.

---

## Epics: feature epics and topic epics

**Any ticket with sub-issues is an epic.** There are two kinds, and each has its own rules:

| | Feature epic | Topic epic |
|---|---|---|
| What it is | One shippable feature built in stages, e.g. the Office Hours block | Work that shares a subject but has no fixed order, e.g. the Drupal 11 upgrade or color contrast fixes |
| Title | `Feature: Office Hours block` | `Epic: Drupal 11 upgrade` |
| Issue Type | `Feature` | `Epic` |
| `epic` label | No (retired 2026-10-28) | No (retired 2026-10-28) |
| Children | One stage ticket per stage that applies, in a fixed chain (see "Feature epics" below) | Spikes, tasks, bugs, and sometimes feature epics, in any order (see "Topic epics" below) |
| Hand-offs | The `router` moves each stage to its owner when the one before it closes | None. Each child is picked up on its own |
| Branch and PRs | Dev pieces target the feature epic's branch, and one integration PR merges to `develop` | Only when the pieces must ship together (see "Branch: together or on their own") |

**How each kind is found.** The Issue Type tells them apart, and the title prefix matches it: `Feature` plus `Feature:` is a feature epic, `Epic` plus `Epic:` is a topic epic. The `router` finds feature epics by Issue Type `Feature` with sub-issues, and `yalesites-pr`'s epic-branch script finds topic epics by Issue Type `Epic`. To list every epic, filter on Issue Type `Epic`, or Issue Type `Feature` with sub-issues. A `Feature`-typed ticket with no sub-issues is a single feature ticket (a small enhancement), not an epic.

**The one exception: a Dev stage with pieces.** A feature epic's Dev stage ticket can have sub-issues of its own (see "Breaking up the Dev stage"). It stays a stage ticket, not an epic: it keeps its `phase: dev` line, its Issue Type, and its place in the chain, and the router keeps handing off on it.

A feature epic can be a sub-issue of a topic epic when it is part of a bigger initiative. The reference feature epic is yalesites-org/YaleSites-Internal#1542 (Office Hours block).

---

## Feature epics

**A `Feature` gets a feature epic: a parent issue with one stage ticket per stage that applies.** Nearly every feature needs work from more than one person: UX, design, development, QA, docs, visual regression. Grooming those tickets up front is how none of them gets forgotten, and the hand-offs between them are what the `router` skill automates. (Older text, the router, and `routing.md` call the stage tickets "phase children" and the feature epic the "feature parent". Same things.)

The exception is a small enhancement: one developer, one Acceptance Criteria list, no UX or design work, and docs that fit as one AC line. That stays a single ticket. If you aren't sure, ask the user.

### Steps

1. **Pick the phases.** Ask which phases apply, as one multi-select `AskUserQuestion` question. Not every feature needs every phase: a backend-only change may skip UX and Design, a feature with no visible block may skip visreg. The phases, their keys, their default owners, and their chain order are in `references/routing.md`. Read it fresh each time rather than working from memory, because owners change there first. Preselect the ones the request obviously needs. Product calls are not a phase; they go through `needs-decision`.
2. **Allowed regions, when the feature is a new block or changes where a block can go.** Ask which Layout Builder regions it may be placed in. There are six regions, more than the 4-option cap above allows in one question, so ask two multi-select questions in one `AskUserQuestion` call:
   1. **Full-width and equal columns:** One column, Banner, Two column (50/50), Three column (33/33/33).
   2. **Two column (70/30) or (30/70):** The main region, The sidebar region, Neither.

   "Not decided yet" has no option of its own: say in the first question that the user can answer Other with "not decided", and treat any answer like that as not decided. Write the answer into the parent's Scope as an **Allowed regions** line, and into the parent's machine block as `allowed_regions: [one_col, half, third, main, sidebar, banner]` (only the ones allowed), or as `allowed_regions` in its `open_decisions` list when not decided. Then carry it into the children:
   - **Design child:** an AC line "Mockups at each allowed region width, plus 360px", with the narrowest one named (the 70/30 sidebar is about 305px at 1440, and it is the width that broke Office Hours late in yalesites-org/YaleSites-Internal#1710).
   - **Not decided yet:** make it an AC item on the UX child ("Decide which regions the block is allowed in"), so it is settled before design starts. Don't guess it, and don't leave it out: `yalesites-design-pass` stops and asks when it is missing.
   - **Dev and QA children:** an AC line that the block is offered in exactly those regions and no others.
3. **Write the feature epic.** Title `Feature: <name>`, Issue Type `Feature`, no `epic` label. The body is a TL;DR, the outcome, the Scope, and a **Phases** list naming each child and its owner. Status, Priority, and Risk go on the parent like any ticket, and the parent's milestone is the release the feature ships in.
4. **One child per phase,** more when a phase splits naturally (two design deliverables, say). Title each `<Feature name>: <Phase>`, e.g. `Office Hours: Docs`, or a more specific title when there are several in one phase. Each child still follows the full Issue Format. Its Acceptance Criteria say what "done" means for that phase, which is what lets the next owner start without a meeting.
5. **Machine block.** Every phase child's closing `<!-- yalesites:agent -->` block includes `phase: <key>` and `parent: yalesites-org/YaleSites-Internal#NNNN`. The router finds phase children by the `phase:` line.
6. **Assign the phase owner** from `references/routing.md` unless the user names someone else. The defaults are Dave (`dblanken-yale`) on Development and Visreg stories, and Michael (`miketullo95`) on UX, Design, QA, Docs, and Visreg site pages. Ask once for the whole set ("use the default owners?") rather than per child.
7. **Status.** The first phase goes to `To Do` (with `claude` if it is Dave's, see step 10). Every later phase goes to `Backlog`, except a `release`-gated phase (Visreg site pages), which goes to `Blocked`. Don't move later phases to `To Do` yourself; the router does it when their blockers finish, except gated phases (the Gate column in `references/routing.md`), which wait for the gatekeeper's go.
8. **Wire it natively.** Add each child as a sub-issue of the parent, then chain them: each phase is blocked by the nearest phase before it that was created, in the routing table's order (UX, Design, Development, QA, Docs, Visreg stories, Visreg site pages). One link per child, never two:

   ```bash
   # Sub-issue: the child's numeric id, not its number
   CHILD_ID=$(gh api repos/yalesites-org/YaleSites-Internal/issues/<child> --jq .id)
   gh api -X POST repos/yalesites-org/YaleSites-Internal/issues/<parent>/sub_issues -F sub_issue_id=$CHILD_ID

   # <child> is blocked by <blocker>
   BLOCKER_ID=$(gh api repos/yalesites-org/YaleSites-Internal/issues/<blocker> --jq .id)
   gh api -X POST repos/yalesites-org/YaleSites-Internal/issues/<child>/dependencies/blocked_by -F issue_id=$BLOCKER_ID
   ```

   A child that already has a different parent must be moved: add `-F replace_parent=true` to the sub-issue call. Read both back (`gh api repos/yalesites-org/YaleSites-Internal/issues/<child>/dependencies/blocked_by --jq '.[].number'`) before reporting the feature as done.
9. **Milestone.** Every phase child gets the parent's milestone, Docs included. The exception is a `release`-gated phase (Visreg site pages): it gets the **next** release milestone after the parent's, because its work can't start until the parent's release ships.
10. **`claude`.** Goes on every phase child assigned to Dave (Development, Visreg stories) at the moment it moves to `To Do`, never earlier, and only with no open `needs-decision`. At creation that means only when Dave's phase is the first one. After that the router adds it on hand-off, and whoever approves a gated Dave phase adds it when moving it to `To Do`. Phases owned by anyone else never get it.

### Breaking up the Dev stage

**The Dev stage gets broken into pieces unless it is a small change.** A small change is one PR in one repo that one developer (or one Claude subagent) can build and prove in a sitting. Anything bigger gets pieces. The event calendar and timeline Dev tickets are the examples of too big for one ticket.

- **One piece, one repo.** Each piece is a sub-issue of the Dev stage ticket and lives in exactly one repo: `component-library-twig`, `atomic`, or `yalesites-project`. Work that touches two repos is two pieces.
- **Small enough for one subagent.** One Sonnet subagent should be able to build the piece and prove it in one PR. If its Acceptance Criteria need more than one PR to show, split it again.
- **Title** `<Feature name> Dev: <piece>`, e.g. `Office Hours Dev: Twig component`. Each piece follows the full Issue Format, gets the feature epic's milestone, and goes to the Dev stage's owner unless the user says otherwise.
- **Machine block:** `parent:` names the Dev stage ticket, and `repo:` names the piece's repo. **No `phase:` line.** The router treats anything with a `phase:` line as a stage ticket and would close or move it.
- **Order inside the stage** is up to the developer. Add blocked-by links between pieces only when one truly needs another merged first (the Twig component before the Drupal block that renders it, say).
- **`claude` and Status.** The pieces start in `Backlog`. The router does not move them: it hands off only the Dev stage itself. Once the Dev stage is in `To Do`, its owner moves the pieces that are ready to `To Do`, and `claude` goes on a piece only with the same confirmation and bar as any ticket (see "Claude pickup").

**How the pieces ship.** Each piece's PR targets the feature epic's branch and is reviewed on its own. `yalesites-pr` picks that branch: a ticket two levels under a `Feature:` epic (piece, then Dev stage, then feature epic) resolves to the feature epic's branch, and the first piece PR creates the branch and a draft integration PR. Once every piece is approved and merged into the branch, the integration PR gets final approval and merges to `develop`. That merge finishes the Dev stage: close it (see "Finishing a phase"), and the chain moves on to QA.

A Dev stage with no pieces works as before: its own PR targets `develop`.

### Finishing a phase

When someone says a phase is done ("design is done for Office Hours", "close out QA on 1542"), or you are wrapping one up in another skill:

1. **Check for scope drift first.** Compare what the phase actually produced (its comments, attached designs, merged PRs, decisions) with the parent's Scope and the Acceptance Criteria of every open phase child after it. If anything changed (an AC added, dropped, or reworded, a region or option cut, a decision that changes what a later phase builds), run `ticket-sync` on the parent and each affected open child so all of them match, and get the user's OK on those edits like any ticket-sync change. No drift, no edits: say so in one line.
2. **Close the phase child** as completed: `gh issue close <n> --repo yalesites-org/YaleSites-Internal --reason completed`. Setting `Done` alone is not enough; the next phase waits on the close. (Development usually reaches `Done` through merge automation; the router closes it on its next run if nobody has. A Dev stage with pieces finishes when the integration PR merges to `develop`.)
3. **Don't move the next phase yourself.** The router hands it off on its next weekday run: it moves it to `To Do`, assigns its owner, and adds `claude` if it is Dave's. A gated next phase waits for its gatekeeper's go. If the user wants it moved now, do what the router would: Status `To Do`, the default owner if unassigned, `claude` if Dave's, and a one-line comment on the parent.

This applies to feature epic stage tickets only. Any other ticket, Dev pieces included, stays open in `Done` until `release-prep` closes it.

### Retrofitting a feature already in flight

A feature that grew a pile of loose tickets can be gathered under a feature epic after the fact. Use the original feature ticket as the feature epic if it is typed `Feature` (retitle it `Feature: <name>`), otherwise create one. Then, for each related ticket:

- Make it a direct sub-issue of the parent (move it with `replace_parent=true` if it sits under a sibling).
- Add `phase: <key>` and `parent: ...` to its machine block. **Append** the block to the end of the body if it has none; never rewrite text someone else wrote.
- Leave Status alone. The router only moves tickets out of `Backlog` (or `Blocked`, for a `release`-gated child), so in-flight work is untouched. It does close any child already sitting in `Done`, since a finished phase child should be closed.
- Leave out tickets that span many features (e.g. "redo all block picker icons"). Link them from the parent's body instead.

Add blocked-by links only between phases that haven't started yet. Linking finished work is noise.

---

## Topic epics

A topic epic (Issue Type `Epic`, title `Epic: <name>`) groups work that shares a subject but has no fixed order: the Drupal 11 upgrade, color contrast fixes, the Views Block Rework. If the work is one feature built in stages, it is a feature epic instead (see above).

Use a topic epic when a request is genuinely too large for one ticket: it touches multiple components or content types, needs several developers, or will clearly span multiple sprints. If you can describe the work in one well-scoped Acceptance Criteria list, it's a ticket, not an epic. A useful gut-check from how epics are usually scoped: if you can't state the outcome in a sentence or two, or the work looks like it's more than about 4–6 weeks, it's epic-shaped.

The reference example is `yalesites-org/YaleSites-Internal#1161` (Views Block Architectural Rework) — the team's lead developer called this one out as working really well. When in doubt about how much detail to include or how to structure something, look at how #1161 handled it.

### Step 1: Ask clarifying questions before drafting

Epics fail most often because scope was never pinned down before work started (see anti-patterns below). Before drafting anything, use `AskUserQuestion` to gather whatever the user hasn't already told you:

- **Problem/goal** — What isn't working today, or what opportunity does this open up? What's the one-sentence outcome this epic delivers?
- **Scope boundaries** — What's explicitly in scope? Is there adjacent work that's tempting to fold in but should really be its own follow-up?
- **Success criteria** — How will you know the epic is done? An epic with no closure criteria never closes.
- **Milestone/timeline** — Does this need to land in a specific release, or is timing open? YaleSites epics ship as a single unit in one milestone once all child tickets are done — they don't span multiple releases. A scoping/spike ticket can land in an earlier milestone on its own if the epic itself isn't ready to commit to a release yet.
- **Known dependencies** — Anything that has to happen first, or any other epic/ticket this depends on?

Stay within PM scope: these are product-goal and boundary questions, not implementation questions. If the technical approach is still unknown, that's expected — that's what the spike ticket in Step 2 is for. Only ask about what's genuinely still ambiguous; skip anything the user already answered in their prompt.

Also ask whether the pieces **must ship together** (see "Branch: together or on their own" below). That one is a product call: ask it, don't guess it.

### Step 2: Decide if a spike/ADR ticket comes first

If the technical approach isn't settled, make the first child ticket a spike or ADR (architecture decision record) — audit the current state and propose a design, to be reviewed and approved before the rest of the child tickets are written or estimated. This was #1162 in the Views Rework epic, and it's why the later child tickets could be scoped accurately. Don't force full detail into every child ticket up front if the design is still an open question — scope what you can, and let the spike inform the rest.

### Step 3: Write the epic (parent ticket)

Use this structure, modeled on #1161. Same GitHub-reading rules as a regular ticket (see "How this reads on GitHub" above): lead with a TL;DR, keep Summary / Scope / Child Tickets visible, and collapse the longer context (Current State, Proposed Approach) into a named `<details>` block.

```markdown
**TL;DR:** [One or two sentences: the outcome this epic delivers and why. Plain language.]

## Summary
[What is being built or changed, and why — the outcome, not just the mechanism]

<details>
<summary><b>Current state and proposed approach</b></summary>

### Current State
[Optional, valuable for refactors/rework: what exists today and why it's a problem]

### Proposed Approach
[High-level shape of the solution — enough for the team to orient, not a full technical design. Point to the spike/ADR ticket for the detailed design.]

</details>

## Scope
[What's in scope — content types, features, user flows, etc. affected]

## Child Tickets (intended order)
- [ ] #XXXX -- [Spike/ADR: design approval before further work, if applicable]
- [ ] #XXXX -- [Child ticket 1]
- [ ] #XXXX -- [Child ticket 2]

## Follow-up Work (Post-Epic)
[Explicitly out-of-scope items this epic unblocks or surfaces. Add each as a native sub-issue of this epic so it's easy to find later, and note it shouldn't be pulled into active work until the epic's milestone closes. Don't create a `<epic-name>-followup` label: those were retired on 2026-10-28, and the `follow-up` label means something else: an action a named person owes, like a reply or a check-in.]
```

Create the child tickets as real GitHub issues first, then reference their numbers in the parent's checklist — GitHub automatically tracks checklist items that reference issue numbers as sub-issues, which is what gives the parent a clean progress view (this is what made #1161 easy to follow).

### Branch: together or on their own

A topic epic uses an epic branch and one integration PR **only when its pieces must ship together**: merging one alone would leave `develop` broken or half-done for editors. The Drupal 11 upgrade is the example. Color contrast fixes are the opposite: each fix is useful alone, so each PR goes straight to `develop` and ships when it is ready.

Record the answer in the epic body, right under the TL;DR, so `yalesites-pr` reads the same thing everyone else does:

- **Ship together:** `> **Base branch:** \`<epic number>-<short-slug>\``, e.g. `> **Base branch:** \`1616-section-color-parity\``. Every child PR targets that branch, and the epic's integration PR merges it to `develop`.
- **Ship on their own:** `> **Base branch:** \`develop\``. Every child PR targets `develop`, and no epic branch or integration PR is created.

Add `ships_together: true` or `ships_together: false` to the epic's `<!-- yalesites:agent -->` block too. An older epic with no Base branch line gets an epic branch, as it always has, so add the line when grooming one whose pieces don't need it.

### Step 4: Set the Epic Issue Type

**Always set the parent's Issue Type to `Epic`** with the `updateIssue` mutation (see the Issue Type note near the top). That's how a topic epic is told apart from a regular issue (and from a feature epic, which is typed `Feature`) on the board, in filtered views, and by `yalesites-pr`'s epic-branch script. Read it back before treating the epic ticket as done. Don't add an `epic` label: it was retired on 2026-10-28.

### Step 5: Write each child ticket using the standard Issue Format

Every child ticket still follows the six-field format above (Description, Acceptance Criteria, Priority, Risk, Type, Labels). An epic doesn't change how individual tickets are written — it just adds a parent that ties them together and gives the whole body of work a shared goal.

### Avoid these epic anti-patterns

- **No defined outcome.** If you can't say what "done" looks like, the epic will never close out. Pin this down in Step 1.
- **The dumping ground.** Don't let unrelated bugs, requests, or "while we're in there" ideas get folded into an in-flight epic — route them to the Follow-up Work section or a separate ticket instead.
- **Scope creep without re-scoping.** If new child tickets keep getting added without the goal itself changing, the epic was probably under-scoped at the start. Pause and revisit Step 1 rather than continuing to bolt things on.
- **Spanning multiple releases.** YaleSites epics ship as one unit in one milestone. If it's genuinely going to take multiple releases, it likely needs to be split into two epics that each deliver independent value.

### Epic Quality Bar

Before treating an epic as ready:

- [ ] Body opens with a TL;DR line, and the longer context (Current State, Proposed Approach) is in a collapsed block
- [ ] Problem/goal and success criteria are stated in the Summary
- [ ] Scope is explicit — in-scope, and out-of-scope/follow-up if relevant
- [ ] The parent's Issue Type is `Epic` (no `epic` label)
- [ ] The body has a `Base branch:` line saying whether the pieces ship together (an epic branch) or on their own (`develop`), matching `ships_together` in the machine block
- [ ] Child tickets exist and are checklisted in the parent
- [ ] If the technical approach is unsettled, a spike/ADR ticket is first in the child list
- [ ] Milestone reflects a single release, not an open-ended span
- [ ] `Scope` and `Child Tickets` reflect current reality — if any child ticket has diverged since the epic was written, run the `ticket-sync` skill before calling the epic ready

---

## Raising a Decision or a Follow-up

When work can't go on until a person does something, mark it so it can't get lost. Two labels cover it, and both are defined in `references/routing.md`:

- **`needs-decision`:** someone has to make a choice. Replaces `question`. Don't apply `question` to anything new.
- **`follow-up`:** someone owes an action, such as a reply, a test, a review, or a check-in with a requester.

Each label goes with a block, in the issue body or a new comment, that names one handle, what they owe, and a date. Use the block formats in `references/routing.md` exactly, since the `router` skill parses them. Then add the label. Ask the user for the handle and the date if they didn't give them. Offer 5 working days out as the default date.

To close one out, post the resolution comment from `references/routing.md` and remove the label. The label is the switch: a block with no label counts as closed.

This works on PRs in the code repos too. Use `gh pr comment` and `gh pr edit --add-label`, since the GitHub connector is read-only on `yalesites-project`.

An open `needs-decision` also blocks the `claude` label (see "Claude pickup" above) and stops the router from promoting that ticket.

---

## Grooming Existing Stub Tickets

When grooming an existing ticket that's missing fields or has a thin description:

1. Read the existing issue body — preserve anything already written
2. Identify what's missing (description too vague, no acceptance criteria, no priority/risk, etc.) — including whether the title is vague, generic, or doesn't match what the description actually says
3. Search the relevant repos for context if the work is technical
4. Fill in the missing fields following the format above, rewriting the title if it doesn't clearly state the work (see "Title" above)
5. If the ticket has no TL;DR line, add one at the top. If it carries a block of platform-fit or archetype analysis inline above the Description, move it into a collapsed **Background and analysis** block — this is a reformat, not a rewrite; preserve the words
6. Use `mcp__github__update_issue` on `yalesites-org/YaleSites-Internal` — **append or replace only the missing sections**, never overwrite content the team has already written

---

## Checking for Drift, Not Just Gaps

Grooming isn't only about filling in missing fields. A ticket can have a complete Description and Acceptance Criteria and still be wrong, because the work moved past what's written and nobody wrote the change back. This shows up most on epics and other long-running tickets, where scope gets resolved in PR reviews or side conversations that never make it into the ticket body itself.

This applies to an established ticket with real history — comments, linked PRs, sub-issues — not the blank-stub case the gap-filling steps above cover. Before treating that kind of ticket as groomed, load the `ticket-sync` skill and run its check. It compares what's written against what's actually been decided and tells you whether anything needs a comment (context only) or an edit (scope/acceptance criteria actually changed). Run this in addition to the gap-filling steps above, not instead of them — see the Quality Bar below.

---

## Quality Bar

Before submitting or updating an issue, check:

- [ ] Title clearly states the specific work, and uses a matching prefix if one applies
- [ ] If Priority is Hotfix, the title carries the `Hotfix:` prefix in front of its type prefix
- [ ] Body opens with a TL;DR line: one or two plain-language sentences, no jargon
- [ ] Platform-fit and archetype analysis is in a collapsed **Background and analysis** block, not inline above the Description (an "already exists" / "conflicts" flag excepted — that stays visible under the TL;DR)
- [ ] Description is jargon-free and makes sense to a non-developer
- [ ] Acceptance criteria covers dev, UX, accessibility, and docs angles
- [ ] For user-facing work, affected archetypes are named and any new-user cost is stated (Step 1b), or the check is explicitly noted as not applicable
- [ ] For a ticket that names a specific block, section layout, or sitewide setting, the one-line adoption figure with its crawl vintage is in the Background and analysis block (Step 1c), or the `yalesites-portfolio` skill was unavailable and no number was estimated
- [ ] Priority reflects actual user/platform impact (don't default to Medium)
- [ ] Risk is set. If unsure, err toward the higher level
- [ ] Type is set — as the native Issue Type field on the issue, not just stated in the body (see the `updateIssue` mutation in the workflow notes above)
- [ ] Status, Priority, Risk, Type, milestone, and assignee were **read back** from GitHub after writing, not assumed from a clean exit
- [ ] No `status:*`, `priority:*`, or `size:*` label is on the ticket
- [ ] Relevant labels are applied
- [ ] Milestone is set to the release the work is actually going into, not whichever open milestone sorted first
- [ ] A visreg site page ticket is in the release **after** the feature's, and in `Blocked`
- [ ] Assignee is set, or the user explicitly chose to leave it unassigned
- [ ] `claude` label is on only if the user asked for it and the ticket is complete enough for an agent to work it unattended
- [ ] For an established ticket with real history, Description and Acceptance Criteria still match what's actually been decided — run the `ticket-sync` skill (see "Checking for Drift, Not Just Gaps" above) if unsure

For topic epics, also run through the Epic Quality Bar above. For a feature epic, also check: one child per phase that applies, each with its `phase:` machine line, its phase owner, and the parent's milestone; native sub-issues and blocked-by dependencies are wired and read back; each child is blocked by exactly the phase before it; only the first phase is in `To Do`, and it has `claude` only if it is Dave's; the feature epic is typed `Feature` with no `epic` label; a Dev stage that is more than a small change has pieces, each in one repo, with `parent:` and `repo:` but no `phase:` line.
