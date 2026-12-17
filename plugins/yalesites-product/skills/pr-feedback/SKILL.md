---
name: yalesites-pr-feedback
description: "The human half of YaleSites PR review, and the only way a PR reaches an approved state. Use whenever the user asks to review, look at, check, approve, or give feedback on a PR, even without the words 'PR feedback' explicitly, e.g. 'can you check PR 1288', 'review this PR', 'is this one ready to merge', 'approve #452', 'what do you think of this pull request'. Covers yalesites-project, component-library-twig, atomic, tokens, and yale-ui-cl (UICL). Picks up the brief the automated pr-prereview pass already wrote (diff read, acceptance criteria mapped, mechanical findings already sent to the dev) instead of re-deriving it, then does what that pass cannot: walks the user through exactly what to test and where (multidev for yalesites-project, Storybook deploy preview plus the sibling yalesites-project multidev for component-library-twig, the PR's own Storybook for yale-ui-cl), runs that plan itself in a visible Playwright browser on yalesites-project multidevs and on yale-ui-cl Storybook (a deployed preview if the PR has one, otherwise built locally from the PR branch) with a screenshot for every pass and fail, settles the product and UX calls the pass held back, turns the answers into actionable developer feedback with exact file/line locations, and posts the review with the right approval state and labels, @-mentioning the assigned developer. Also handles several PRs in one pass when more than one is named or the whole queue is in scope, e.g. 'review 1560, 1572 and clt 728', 'go through my review queue', 'clear out needs review'. With --prep it runs unattended instead: it does the brief, test plan, and driven run ahead of time and leaves a review board packet for the later review to open, posting nothing to GitHub."
argument-hint: "[repo#number, or several for batch mode, or nothing to sweep the review queue] [--as code|functional|design|a11y|product] [--prep]"
---

# YaleSites PR Feedback Skill

## Overview

This skill is the **human half** of YaleSites PR review. The automated half, `pr-prereview`, runs every two hours: it reads the diff, checks it against the ticket, hands mechanical problems straight back to the developer, and writes a brief. It can never approve anything.

This skill picks up that brief and does what the automated pass deliberately cannot: put eyes on the running thing, settle the product calls, and post a real review with an approval state and labels. **Nothing reaches an approved state without going through here.**

So the order of work is: work out whose review this is, load the brief, spot-check it, walk the user through testing, get their calls, then post. The diff deep-dive is not repeated here, and re-deriving it is the main thing to avoid.

**The review is scoped to the reviewer.** Step 0 resolves who is running this and which review dimensions are theirs to rule on, from their own profile first and a shared login map second, and the rest of the steps ask, write, and label within that scope. A reviewer it cannot place gets today's behavior in full, ungated, which is the one guarantee this arrangement makes.

**Repos in scope:** `yalesites-org/yalesites-project`, `yalesites-org/component-library-twig`, `yalesites-org/atomic`, `yalesites-org/tokens`, `yalesites-org/yale-ui-cl` (UICL)
**Issues live in:** `yalesites-org/YaleSites-Internal` (PRs link to them in the body, usually as a `#XXXX` reference or full URL)

Don't guess at a repo. If the user gives a bare PR number without one, ask which repo it's in, or check the URL if they pasted one.

**Reviewing more than one PR?** Read `references/batch-mode.md` before starting, and follow it
instead of running the steps below once per PR. It applies whenever the user names two or more
PRs in one prompt, or scopes the ask to the queue as a whole ("review everything in needs
review", "what's in my queue"). It fans the brief-loading and spot-checking out to one subagent
per unit of work, assembles a single testing sitting grouped by environment, and batches the
held product calls. What it deliberately does not batch is the approve or request-changes call:
that stays one explicit ruling per unit of work, because a blanket approval posted across six
PRs under the user's account is the worst thing this skill can do.

**Running with `--prep`?** Read `references/prep-mode.md` and follow it instead of the steps
below. Prep mode runs unattended, usually on a schedule: it does Steps 0 to 3 ahead of time,
drives the multidev headless, and leaves a review board packet for each PR. It never posts to
GitHub. A later review on the same PR picks the packet up at Step 1.

---

## Step 0: Work out whose review this is

**Do this first, before loading anything.** Who is running this decides which calls are worth
putting to them, which feedback the review can honestly claim, and which `pass ___ review` label
it may apply. Reviewers on this team do not all review the same thing, and a review scoped to the
repo instead of the reviewer asks a design reviewer to gate code and stamps a functional-review
label on a design pass.

Resolve it in this order and stop at the first hit:

| Order | Source | How |
|---|---|---|
| 1 | **The reviewer's own profile** | `cat ~/.claude/yalesites/pr-feedback/reviewer-profile.md` |
| 2 | **The shared login map** | `gh api user --jq .login`, then look the login up in `references/reviewer-roles.md` |
| 3 | **No match** | Today's behavior, in full, ungated. See below. |

The profile wins over the map when both exist, because the person wrote the profile and the map
was written about them.

**An unmatched reviewer gets today's full behavior. This is the guardrail, and it does not bend.**
No dimension filtering, every held call put to them, the pass label picked from the repo as it
always was. This feature can make the review sharper for someone it recognizes; it can never make
the review *smaller* for someone it does not. A missing profile is a normal state, not a
misconfiguration, and `gh` not being authenticated resolves here too.

**Say which way it went, once, in chat, before Step 1.** One line, so the reviewer can see the
scoping rather than discovering it three steps later when a question they expected never arrives:

```
Scoping this to your profile: Product Manager, ruling on functional and product.
Code and design calls will be surfaced but left for whoever owns them.
```

```
No reviewer profile and no role-map entry for `<login>`, so this runs unscoped: every held call
comes to you and the pass label comes from the repo. Want me to set up a profile? /reviewer-profile
```

Offer `reviewer-profile` on the unmatched path, once, and then drop it. Do not re-offer it later
in the run and do not block the review on it.

### The `--as` override

`/pr-feedback 1560 --as code` scopes this one run to the named dimension or dimensions
(`--as code,a11y`), whatever the profile says. It exists for covering a lane that is not normally
yours: someone out, or a PR nobody else can get to. Scoping is a default, not a lock.

Say the override is active and that it overrode the profile, and treat the named dimensions as
the reviewer's own for the rest of the run, including the pass label. `--as` with no dimension, or
an unrecognized one, is a question to the user rather than a guess.

### What the rest of the skill does with this

| Step | Effect |
|---|---|
| 3b | Held calls outside the reviewer's dimensions are named as out of lane, not put to them and not dropped |
| 4 | Composed feedback covers the reviewer's dimensions only |
| 8 | The pass label comes from dimension and repo together, never repo alone |

Nothing else changes. Steps 1, 2, 3, 5, 6, 7, 9, and 10 run identically for every reviewer: the
brief is the brief, the environment is the environment, and the approve or request-changes ruling
is always the user's.

## Step 0b: Title the session so it can be found again

Reviews get done in batches, and the sidebar fills with auto-generated titles that all read
alike. Set the session title from the PR numbers **before Step 1**, so a review can be found
weeks later without opening it.

Call `mcp__ccd_session_mgmt__set_session_title` once, with the scope that matches the ask:

| Scope | Title |
|---|---|
| One PR | `PR review: yalesites-project #1560` |
| Named batch | `PR review: 1560, 1572, CLT 728` |
| Queue-wide sweep | `PR review queue: 2026-09-22 (5 PRs)` |

- Bare numbers mean `yalesites-project`. Name the other repos: `CLT 728`, `atomic 521`,
  `tokens 94`, `UICL 57`.
- **A queue sweep has no numbers in the prompt**, so it gets titled after Step B1 confirms the
  work set, using today's date and the unit count. This is the case that needs a title most, because
  the auto-generated one carries nothing at all.
- Keep it short enough to read in a narrow sidebar. Past three PRs, name the first two and add
  `+N more`.
- **Title once.** Do not retitle as the run progresses and do not append outcomes to it. The
  title is for finding the session, not for reporting on it.
- **The tool is desktop-app only.** When it is not available, skip this step silently: no
  mention, no fallback, no error. A CLI run loses nothing else.

## Step 1: Load the pre-review brief

The `pr-prereview` pass runs every two hours and deep-dives every PR that enters the review
queue. By the time a PR reaches you it has already read the diff, mapped it against the
ticket's acceptance criteria, answered what it could answer alone, fixed nothing but handed
anything mechanical back to the developer, and written down the rest. **Start from that
brief, not from the diff.** Re-deriving it is the single biggest waste in this review.

1. Get the PR's current head and basics:
   ```
   gh pr view NUMBER --repo yalesites-org/REPO \
     --json title,url,headRefOid,author,assignees,labels,isDraft
   ```
   Then check for a prepped board first (see "Start from a prepped board" below). When there is
   a current one, it already covers this step, Step 2, and the browser run in Step 3.
2. Read the brief at `~/.claude/yalesites/pr-prereview/briefs/{repo}-{number}.md`.
3. Compare the brief's **Brief written against SHA** line to the PR's `headRefOid`.

| Brief state | What to do |
|---|---|
| Present, SHA matches head | **Use it. Skip Step 2 entirely.** This is the normal path. |
| Present, SHA is behind head | Use it for context, then read only the new commits: `gh pr diff NUMBER --repo yalesites-org/REPO` and compare against the brief's claims. Tell the user which parts of the brief may be stale. |
| Absent | Invoke the `pr-prereview` skill scoped to this one PR, in dry-run mode: `pr-prereview {repo}#{number} --dry-run`. It writes the brief without posting anything to GitHub or touching a label. Then continue here. On `yalesites-project` and `yale-ui-cl`, the Step 3 browser run still happens: start its setup (for UICL, the preview check, checkout, install, and Storybook start) while this brief is written. |

The dry-run fallback matters: it means this skill has exactly one deep-dive implementation
to maintain, living in `pr-prereview`, and a PR the schedule never saw still gets reviewed
properly rather than shallowly.

### Start from a prepped board

Prep mode (`references/prep-mode.md`) may already have done Steps 1 to 3 for this PR, including
the driven run. Check before loading anything else, with the head from step 1 and the scope
Step 0 resolved (the reviewer's dimensions as a comma list, or `all` on the unscoped path):

```bash
python3 <skill-dir>/scripts/review-prep/prep_status.py get REPO#NUMBER --head <headRefOid> --scope functional,product
```

**Check the whole unit, not only this PR.** The entry's `unit` field lists every PR the packet
was built for: prep mode groups siblings the way `references/batch-mode.md` Step B1 does, every
open PR whose title carries the same leading ticket number, and records that list when it claims
the unit. For each sibling in `unit`, get its `headRefOid` with the same `gh pr view` as step 1
and run `get` on it too, with the same `--scope`. The unit is prepped only when **every** PR in
it reads `ready`. When any sibling reads anything else, take that row below for the whole unit:
the packet's plan, driven results, and questions describe the unit at the heads it was prepped
at, and a sibling that moved makes them describe old code. If the brief, read on the `ready`
path, names a sibling that `unit` does not list, the unit grew after the prep, or a sibling's
title is missing its ticket number, so run the review the normal way.

| `state` | What to do |
|---|---|
| `ready` | **Start from the packet.** Read `prep.json` and `plan.md` in its `packetDir` (a versioned folder, `packets/<id>-<sha7>-<builtAt>`; take the path from the entry, never build it from the id), and the brief its `briefSha` names. Tell the reviewer in two or three lines when it was prepped, the driven result counts, and how many questions the board holds. Show every `fail` screenshot from `prep.json` in chat, failures first, as `drive-it.md` does live. Then skip to Step 3b and open the board on the prepped packet. Steps 2 and 3 are done. If the reviewer already answered this packet in a dashboard (`references/review-board.md` Step R1, "Answered already"), do not open the board: go to Step 3b and use those answers in place of the board. Only the board is skipped: still run "Before asking anything, check what's already open" and turn any `defer` answer into a `needs-decision` block per "Open calls go on the record" |
| `running` | A prep run is working on it now. Say so, and offer to wait for it or to review now. Never drive the same multidev from two sessions at once |
| `stale` | The developer pushed after the prep, or the packet was built for a different reviewer scope: `reason` says which. Say so, then run the review the normal way. The old packet is not reused. If `previousState` is `running`, a prep run is still driving the old head on this multidev: wait for it to finish, or for its 90-minute TTL, before any browser run of your own |
| `failed` | Say the recorded reason in one line, then run the review the normal way, **after clearing what the prep run left on the multidev** (below). An `interrupted` reason means the run died before its own cleanup and never wrote `prep.json`. A failure from the environment (no multidev, branch not deployed) usually fails the live run too, so check it first. A failure is only reported against the head it was recorded on; after a push it reads as `stale` |
| `unreadable` | `status.json` is corrupt. Say so in one line, with the script's `reason`, then run the review the normal way. No prep run can write until someone fixes or removes the file; the next one that tries copies it aside as `status.json.corrupt-<timestamp>` and stops |
| `none`, or the script is missing | Run the review the normal way, without comment |

**Clear what a prep run left before any live drive.** Whenever the entry reads `failed`, or
`stale` with a `previousState` of `running` or `failed`, and carries a `runDir`, read `.created`
in that folder (the prep run's drive-it folder) and run `drive-it.md` Step D5 on every line
that is still on the multidev, before Step 3 drives anything. An interrupted run never reached
D5, and a push does not clear a multidev's content, so its `qa-<role>` users and test pages are
still there and would collide with the live run's. D5 checks each item before removing it, so
running it over a list a finished run already cleaned costs nothing. If `prep.json` says
cleanup failed, name the items still on the multidev before anything else: they were left by
the prep run and need removing the same way.

On the `ready` path, the review still owes everything after Step 3b: the reviewer's rulings,
which the board's last page gives per PR, and Steps 4 to 10. A prepped board saves the wait,
not the review.

**The brief is local and stays local.** It contains the product calls the audit is forbidden
to publish. Nothing from its "Your calls" or "Not checked here" sections goes onto GitHub
verbatim. What goes on GitHub is the outcome of Step 3, after the user rules on it.

## Step 2: Spot-check the brief, do not re-audit it

Only on the stale or absent paths above does this involve reading much diff. On the normal
path, check the brief where being wrong would be expensive and take the rest:

- **Every "Not covered anywhere" AC item.** Confirm it against the diff before it reaches
  feedback. A false unaddressed-AC claim is the most costly error this review can make: it
  sends a developer to build something that already exists, usually in a sibling repo.
- **Anything in the brief you have concrete reason to doubt.** Not a general audit, a
  specific doubt.
- **Nothing else.** If the brief says a question is answered and shows what it checked, that
  is the answer. Do not re-check it to feel thorough.

What the brief could not do, and you are here for:

- Judge whether the ticket's acceptance criteria were the right ask in the first place.
- Weigh the product calls the audit deliberately held (copy, defaults, role gating, scope,
  UX). These are in the brief's **Your calls** section, already phrased as questions.
- Put eyes on the thing actually running. That is Step 3.

## Step 3: Walk the user through what to test

**This is the skill's main output.** Everything before it was preparation and everything
after it is posting. The reviewer is usually not the developer who built it, whatever their
role: the useful thing this skill produces is a short, concrete answer to "where do I go and
what do I click."

The brief's **Where to test** and **Draft test plan** sections are the starting point. Treat
the draft as a draft. The audit has never seen the feature work and its plan will be
over-thorough in some places and thin in others. Cut it down to what genuinely needs a human
looking at it.

### Size the blast radius with real usage data

When the PR changes a block's template, styles, or data model, or ships an update hook
against a block or setting, use the `yalesites-portfolio` skill if it is available (it
ships in the separate `yalesites` plugin; if it is not installed, skip this step and don't
estimate usage numbers). Say in the test plan how many sites the change touches ("grand
hero renders on 202 of 296 crawled sites, as of the 2026-10 crawl") and name 2-3 of the
heaviest-usage sites from the block's `Top sites` line in its `references/block-usage.md`.
Those live sites run the current code, so they are where to see current behavior and
where to find the content shape to recreate on the PR's preview (the multidev, or the
sibling yalesites-project multidev for a component-library-twig or atomic PR); they are
not where the change gets tested. A yalesites-project multidev carries one site's content,
so the plan says "build a page shaped like poorvucenter's grand hero on the multidev and
check it there", never "check it on poorvucenter". A regression in a 70%-adoption block is a
platform incident; the same bug in a 5% block is a patch. The test plan should reflect
which one this is. Skip this step for PRs that don't touch a measurable block or setting:
don't pad reviews with usage trivia.

### Lead with the environment, and be specific about what it can show

Resolve the URL from the brief. If the brief says there is no environment, say that first,
because it changes what this review can conclude.

| Repo | Where | What it cannot show |
|---|---|---|
| `yalesites-project` | Pantheon multidev, the full CMS | Nothing, this is the real thing |
| `component-library-twig` | Two: the Netlify deploy preview (Storybook) and the sibling `yalesites-project` PR's multidev (below) | The Storybook preview cannot show Layout Builder placement, editor field labels, role gating, or anything that depends on Drupal passing real values in; those steps go on the multidev. With no sibling multidev, say the review is Storybook only |
| `atomic` | No preview of its own. The sibling `yalesites-project` PR's multidev (below) | If there is no sibling, there is no deployed way to see this. Say so. |
| `tokens` | No preview of its own. The sibling `component-library-twig` PR's Storybook preview, plus that PR's sibling `yalesites-project` multidev when one exists | With no `component-library-twig` sibling, there is no deployed way to see this. Say so. |
| `yale-ui-cl` | The PR's deployed Storybook preview if it has one (none do yet), otherwise Storybook built locally from the PR head (`drive-it.md`, "The `yale-ui-cl` path"). Its GitHub Pages Storybook (`https://yalesites-org.github.io/yale-ui-cl/`) builds from `main` only, so it is the baseline, never the PR's environment | Anything that depends on a consuming site: how YaleSites or another app passes real values in |

**Finding the sibling multidev.** Since every `component-library-twig`, `atomic`, or `tokens`
PR gets a `yalesites-project` PR on the same branch name (the `yalesites-pr` skill's
"Multidev-only PR"), the sibling usually exists even when the ticket has no
`yalesites-project` code. Read the PR body's `Other work completed in: yalesites-org/REPO#NNN`
lines and take the `yalesites-project` PR named there. That is either a real sibling with its
own code or the test-only one: title ending ` — For multidev only`, label `don't merge`. Both
build a multidev at `https://pr-{that PR's number}-yalesites-platform.pantheonsite.io`, so use it
either way, and name that PR next to the URL so the mismatched number makes sense. For `tokens`,
follow the link to its `component-library-twig` PR, then that PR's link to the
`yalesites-project` PR. With no link, fall back to an open `yalesites-project` PR on the same
head branch (`gh pr list --repo yalesites-org/yalesites-project --head {branch} --state open`).
The test-only PR is only an environment: it is never reviewed on its own, and the queue
filters (`references/batch-mode.md` and `pr-prereview`'s queue) keep skipping it.

**Split the plan by environment.** For a `component-library-twig` PR with a sibling multidev,
steps about how the component looks and behaves in isolation (variants, controls, widths) go to
the Storybook preview, and steps about what an editor or visitor sees in Drupal (Layout Builder
placement, field labels, role gating, real content) go to the multidev, each with its own full
URL. The multidev deep links follow the same visreg slugs as a `yalesites-project` PR.

Full patterns and the direct visreg content URLs are in
`pr-prereview`'s `references/preview-environments.md`. Do not restate the block slug table
here, and do not guess a URL: the brief resolved it by probing, so use what it resolved.

When the only environment is Storybook (no sibling multidev) and the ticket's acceptance
criteria are about what an **editor** can do, say plainly that the preview cannot answer that. It is a real limit on the
review, not a detail.

### Then give the steps

Short numbered list. Each step is a link, an action, and what should happen:

```
1. Open <direct URL>. The table headers should each carry scope="col" (check with the
   inspector or a screen reader).
2. Drag that block into a 33% section. Expected: no horizontal scrollbar at 1440px or 360px.
3. Log in as an editor, not platform admin. Expected: the new control is visible.
```

Rules that make this useful instead of noise:

- **Cover the acceptance criteria first, then the blast radius.** After the AC steps, read
  `references/beyond-ac-checks.md` and add the rows whose trigger matches what the diff
  touches: other places that share the changed code, other section layouts and themes,
  in-between widths, other content types, existing content. About half of past manual review
  findings sat outside the AC, so a plan that stops at the AC misses them. A row whose trigger
  matches gets run; skipping one needs a stated reason before testing starts, and "already
  known" is not one. Row 1 (other places that share the changed code) starts from the
  brief's **Regression surface** section, which names each consumer and where to see it.
  Every consumer listed there gets a step; a brief without that section predates it, so do
  the grep yourself.
- **Flag any step that needs a role other than platform admin.** The user is a platform admin
  by default, so a role-gated step silently passes for them and fails for everyone else. This
  is the single most common thing a PM review misses. A `drush uli` login is user 1, which is
  not a platform admin either; see "Roles" in `references/beyond-ac-checks.md`.
- **Keep it to what a human must see.** If CI already proves it, or the audit already verified
  it from the code, leave it out and say the audit covered it.
- **Say how long it should take.** Three steps or ten changes whether this happens now.

This is a walkthrough for the user in chat, not a GitHub comment. Do not post it, and do not
copy it onto the ticket as Release Testing Steps. (The `release-prep` skill owns those, later,
once the behavior is settled.)

### Then drive it, or hand it off

**Every `yalesites-project` review gets a driven browser run.** A current prepped board
(Step 1) already carries one, so it is not repeated. Otherwise it is not optional, and it
does not depend on where the brief came from. A brief the scheduled `pr-prereview` pass wrote,
a stale one refreshed from the new commits, and one written at the start of this session by
the Step 1 dry-run fallback all lead to the same run. Do not offer the hand-off walkthrough as
an alternative, and do not ask whether to drive it. Read `references/drive-it.md` and follow
it: preflight (including proof the server runs the branch, since green CI does not show that),
the brief and plan before any testing, create test content without asking (running the skill
is consent, `drive-it.md` Step D1), log in per role with
`drush uli`, run each step in a visible Playwright browser while the user watches, screenshot
every result (pass, fail, ask, or blocked), record a short clip where the step is about
behavior over time (a dialog, focus order, an AJAX rebuild), check the Drupal log, and clean
up (settings reverted, test content kept on a PR multidev so the reviewer can recheck it).
Show the screenshots as the run goes, failures first. Checks marked `ask` in
`references/beyond-ac-checks.md` are never ruled on by the browser run; they go to Step 3b with
their screenshots.

**Every `yale-ui-cl` review gets a driven browser run too,** under the same rules: required,
not offered, and not repeated when a current prepped board already carries one. Follow "The
`yale-ui-cl` path" in `references/drive-it.md`: check first for a deployed Storybook preview
and drive that if the PR has one; otherwise build Storybook locally from the PR head in a
checkout the skill owns, drive the stories, screenshot every result at the widths the plan
names, record clips for behavior over time (focus order, menus, tabs and accordions, pagers),
and capture side-by-sides against the published UICL Storybook on `main` and the matching CLT
story for parity and change questions. Then stop the server and remove the checkout.

**No brief yet is not a reason to skip the run.** When Step 1 has to write the brief itself,
open the browser and do the setup (log in, create the test page) while the brief is being
written, then start testing once the plan exists. The user gets something to watch without the
run getting ahead of the plan.

**The hand-off walkthrough is for what cannot be driven, and only that.** That covers
`component-library-twig` Storybook, `atomic`, and `tokens`; a `yalesites-project` PR whose
drive-it preflight fails (no multidev, a server not running the branch, a cloud session, a
machine without Terminus or Node); and a `yale-ui-cl` PR with no deployed preview whose local
preflight fails (no Node, no `YALESITES_BUILD_TOKEN`, `npm ci` failed, Storybook did not
build, a cloud session). For a failed preflight, say which check failed, hand the plan to the user, and offer to
run the browser pass as soon as the cause is fixed: a skipped run is a gap in the review, not
a different kind of review. Write the hand-off plan for someone reading it on a second monitor
with the PR open.

**Hand-off never means no pictures.** A hand-off covers the steps a human has to do (an
editor's view, Layout Builder, a role), not the screenshots. Every board question about
something a person can see (layout, size, spacing, wording, color, a message, a Storybook
story) carries at least one `image` or `compare` block, and that holds in prep runs and live
runs alike. So for `component-library-twig`, and for `atomic` or `tokens` through the sibling
preview, open the Storybook deploy preview story in Playwright and screenshot it, even when
the rest of the walkthrough stays hand-off. Where the question compares two states (current
against this PR, two widths, two variants), screenshot both: the published Storybook story on
`main` as `Published:` and the deploy preview as `Preview:`, in one `compare` block. When the
preview is down or the story is missing, screenshot the closest thing that shows the problem
(the published story, the sibling multidev, the PR's own screenshots) and say so in the
caption; never leave a visual question bare. Only process questions (which release it ships
in, who owns a follow-up) are exempt, and they say so with `"process": true` in the packet
(`references/review-board.md`, "Every visual question gets a picture"). The packet check
fails any other question with no picture.

## Step 3b: Get the user's calls and their own feedback

Two parts, and neither is optional.

**Ask them on the review board, not in a chat text box.** Read `references/review-board.md` and
follow it. The board is a local page that shows each held call with its screenshot at full size (or its clip),
numbered callouts on the exact spot, the ticket or PR text with the key line highlighted, and big
option cards. The reviewer can pin, box, and comment on what they see, and one click sends it all
back. Both parts below go on it, Part 2 as the last page. `AskUserQuestion` is the fallback for
the cases that reference lists (no in-lane calls, no local browser, or a reviewer who prefers
chat). The sorting rules below decide what goes on the board, and they do not change.
When Step 1 found a current prepped board, the packet is already built: serve it from this
session's own packets folder through a symlink (`review-board.md` Step R1) instead of building a
new one. When the reviewer already answered that packet in a dashboard (Step R1, "Answered
already"), those answers stand in for the board: do not open it, but the rest of this step still
applies, including the open-decision check and the `defer` handling under "Open calls go on the
record". Its `prep.json` carries every held call tagged by dimension, so the out-of-lane calls to
name below come from there.

**Part 1, the held calls.** Put the brief's **Your calls** items to the user. They
are already scoped to real product decisions (copy, defaults, role gating, scope) because the
audit was forbidden to decide them, so put them to the user in the brief's own words where they
are already clear. Every `ask` screenshot from the driven run goes in as that call's context.
Every `blocked` step from the run is a question too, phrased as `drive-it.md` "Handing results
to the rest of the skill" says, so a step nobody could check is put to the reviewer, not left in
`results.md`.

**Sort them against the reviewer's dimensions from Step 0 first.** Every held call belongs to one
of the five dimensions, usually obviously: a copy or defaults question is `product`, a keyboard
path is `a11y`, a spacing question is `design`, an implementation-approach question is `code`.

| The call is | What to do |
|---|---|
| In the reviewer's dimensions | Ask it, as you would have anyway |
| Not in their dimensions | **Name it, do not ask it.** One line: what the call is, which dimension it belongs to, and who owns it if the role map names someone |
| Unclear which dimension | Ask it. Scoping is a filter on questions that clearly are not theirs, not a reason to lose one |
| Anything in the profile's **Always ask me about** | Ask it, even if the brief never held it and even if it sits outside their dimensions. That section is a floor the reviewer set for themselves |

**Out-of-lane calls are stated, never dropped.** The brief raised them for a reason, and this
review is where they would otherwise disappear. Listing them also tells the reviewer what the
posted review will *not* cover, which is what makes a scoped approval honest:

```
Two calls are outside your lane, so I have left them:
- The `--variant` default on line 88 is a code call. That one is for our lead developer.
- The 12px gap under the heading is a design call, April's.
Neither gates your functional approval. Want me to raise them as decisions for whoever owns them?
```

On the board, they go in the PR's unit as `notAsked` and show on its lead-in, with no chat
message and no offer. On the chat fallback, offer to raise each one as a `needs-decision` on the PR (see "Open calls go on the record" below), with **Decides** set to the owner the role map names for that dimension. When no one in `references/reviewer-roles.md` owns the dimension, ask the reviewer who should decide. Skip it if the reviewer says no.

**On the unscoped path from Step 0, none of this applies.** Every held call goes to the user, as
it does today.

If the brief's Your calls section is empty, say so plainly rather than inventing questions.
An empty section means the audit found nothing that needed a human ruling, which is a real
and common outcome. Say it is empty even when the reviewer is scoped, so an empty brief and a
fully-out-of-lane brief do not look the same from the outside.

### Open calls go on the record

Anything this review leaves open must end up on GitHub with a name and a date, not only in this chat. That is what puts it in the owner's queue: the `router` brief and the work dashboard both read these labels. The labels, block formats, and resolution lines are defined in `../ticket/references/routing.md` ("Waiting on a person"). Use them exactly, since the router parses them.

**Before asking anything, check what's already open.** Read the PR and its linked issue for an open `needs-decision` or `follow-up` (labels plus the latest `## Decision needed` / `## Follow-up needed` block):

```bash
gh pr view NUMBER --repo yalesites-org/REPO --json labels,body,comments \
  --jq '{labels: [.labels[].name], blocks: [(.body, .comments[].body) | select(test("## (Decision|Follow-up) needed"))]}'
```

Put any open decision that names the reviewer to them first, ahead of the brief's calls. If they answer it, post the resolution line from `routing.md` (`## Decision: (b), decided by Michael on 2026-11-03. Reason: ...`) as part of Step 9, and remove the label in Step 8.

**Raise a block when a call stays open:**

| What happened | What to raise | Who |
|---|---|---|
| A held call is out of the reviewer's lane, and they said yes to raising it | `needs-decision` on the PR | Decides: the dimension's owner from the role map |
| The reviewer can't call it yet ("let me think," "I want to see the real site," "check with Chris") | `needs-decision` if it's a choice, `follow-up` if someone owes an action | The reviewer, or whoever they name |
| The review requests changes that hinge on an unanswered product question | `needs-decision`, and say in the review body that the changes wait on it | The decider |

Default **Needed by** to 5 working days out unless the reviewer gives a date. Post each block as its own PR comment in Step 9, before the review itself, and add the label in Step 8. Then tell the reviewer what you raised, in one line each.

**Never raise one silently.** Each block is a public ask of a named person, so confirm the list with the reviewer before posting, the same way the review body is confirmed.

**Part 2, their own read.** Always ask what they noticed, separately from your questions. They
may have tested the multidev before starting this session, or carry context from a meeting the
diff cannot show. Ask even when your own analysis turned up nothing: their input is a
first-class input to this review, not a fallback for when you are stuck. Pins, boxes, and
comments they leave on the board count as part of their own read.


## Step 4: Turn the user's answers into actionable feedback

Once the user responds, your job is translation: turn their (possibly short, possibly informal) input into feedback a developer can act on without a follow-up round trip.

**Scope the composed feedback to the reviewer's dimensions from Step 0.** The brief carries
findings across every dimension, and the temptation is to pour all of them into the review body
because they are sitting right there. Don't. A design reviewer's review must not carry code-level
file-and-line notes they never made: the developer reads the whole body as that person's review,
and follows up with them on notes they cannot defend.

So: the reviewer's own observations and the brief findings inside their dimensions go in the body.
Findings outside their dimensions stay out of it, having already been named in Step 3b. The
mechanical ones among them already went to the developer from the automated pass, so they are not
lost by being left here.

If that empties the body completely, say so. An approval with no feedback is a normal outcome and
Step 6 already handles a feedback-free approval.

**On the unscoped path, no filtering. Everything the user's answers support goes in.**

For every point that does go in:

- **Name the file and line(s)** from the brief's acceptance-criteria coverage map, or from the diff if Step 2 had to read it (`path/to/file.php:42` style, or the closest anchor if exact lines shifted).
- **Say what to change**, not just what's wrong. "This should check the user's role before rendering" beats "this seems off."
- **Say why**, tying back to the issue or a concrete risk (a11y, broken state, security, mismatched spec), one line is enough.
- **Separate blocking from optional.** If the user's feedback includes both must-fix items and nice-to-haves, label them so the developer doesn't have to guess what's gating merge. There is no third bucket. Anything the reviewer expects to see changed before merge is blocking, however small (a wording fix, a doc line, a rename). "Optional" means the developer can skip it and merge without anyone following up. Never write "edits before merge (non-blocking)": it is a contradiction, and Step 6 turns it into the wrong review event.

Keep the tone direct and collegial, matching [[feedback_ticket_tone]] (if this memory exists for the person running the skill), no "PM-approved," no "do not push back," no ownership stamps. State the feedback and let it speak for itself.

**New scope found mid-review doesn't automatically become a new ticket.** If reviewing the diff surfaces functionality worth adding beyond what the linked issue asked for, don't default to grooming it into a separate backlog ticket, ask the user first: as a question on the board, in that PR's group, when Step 2 found it (`references/review-board.md`), or in chat on the fallback. They may want it folded into the existing ticket instead (edited in after the PR merges) with the new functionality just drafted as a PR comment for the developer to see now.

**Voice:** if a personal writing-voice skill exists for whoever is running this, check for it and apply it, the comment is going out under that person's name. If none exists, default to a plain, direct, dev-facing tone: specific, unadorned, no forced friendliness.

**Exception, stay singular ("I"), not "we."** This overrides any writing-voice skill's default person, even if that skill normally speaks as "we" (e.g. `michael-voice`). PR feedback is one reviewer's read on the code, not an org-wide statement, so write it in first person singular: "I think this should check the role first," not "we think." Apply this to every comment this skill posts, clarifying questions, the review body, and any follow-up ticket offers from Step 5.

### How this reads on GitHub

The review body is read by a person first. Compose it per `../ticket/references/github-communication-format.md` and write it per `../ticket/references/github-writing.md`:

- **Open with a TL;DR line**, the outcome in one or two sentences. "Approving. One optional note about the empty state." / "Requesting changes: two blocking items, both about role gating."
- **Keep visible:** the TL;DR, and on a request-changes review the numbered list of blocking items (one line each, what to change, which file).
- **Collapse into `<details>` blocks with named summaries:** the per-item detail (file/line references, why it matters, how to fix), the optional/nice-to-have items, "what I checked" notes, and the visreg-coverage and documentation follow-up discussion from Step 5. Group them, two to four blocks, not one per point.
- **Close with a `<!-- yalesites:agent -->` block** holding the acceptance-criteria coverage map from the brief, what this pass checked, and the file/line index. That payload is what the next agent would otherwise re-derive from the diff, and no person needs to read it. Never put the approve/request-changes call or a blocking item in there: if it changes what someone does, it stays visible.
- The same TL;DR-first shape applies to the Step 3 clarifying-question comment if it goes to GitHub rather than staying in chat.

**On the words.** `github-writing.md` caps a review's visible layer at 250 words, the tightest of any surface, because a reviewer's verdict is the whole point and everything else is support. It also carries the one exception that matters here: a review is argument, not procedure, so the 20-word sentence cap and the one-instruction rule are relaxed for rationale, and only inside a collapsed block. The word swaps, active voice, and the no-em-dash rule still apply everywhere.

Check the draft body before posting:

```bash
python3 ../ticket/scripts/check-github-text.py review.md --surface pr-review
```

## Step 5: Offer the follow-up tickets the brief already found

The audit's brief has a **Follow-ups worth a ticket** section. It covers both checks that used
to happen here, so this step is now offering them, not finding them.

**Both are non-blocking.** Neither affects the approve or request-changes call in Step 6. Say
that explicitly when raising them, so an offer to open a ticket does not read as a condition
on this PR.

**On the board, these offers are questions, built with the rest of the packet.** Each gets an
`approve`-verdict "Ticket it" option and a "Skip" option in its PR's group; the docs offer's
options name where the doc lives. Act on the answers after the board is sent, without asking
again. The wording below is for the chat fallback.

**A. Visreg coverage gaps.** The brief flags a brand-new block, or a new variant, field, or
option on an existing block, that the shared visreg content set will not represent. The
consequence is worth stating when you raise it: the next PR to touch this area will have no
reference page either, so the gap compounds. Offer a follow-up ticket as a heads-up, not an
`AskUserQuestion`. If they want it, **invoke the `ticket` skill** to create it, assigned to
whoever is running this, with acceptance criteria naming the specific block and the page it
belongs on under `/blocks-for-visreg` or `/content-types`.

**B. Documentation.** The brief flags a documentation item in the ticket's acceptance criteria
that the PR does not include, or user-facing behavior changing with no doc change anywhere.
Offer a follow-up ticket. If they want it, **invoke the `ticket` skill** to create it, with:

- **Assignee:** whoever is running this skill (the PM), not the PR's developer.
- **Title prefix:** `Docs:`, per the `ticket` skill's conventions.
- **Where it lives:** ask which applies. External and editor-facing is yalesites.yale.edu.
  Internal is Teams, or GitHub (the org-wide internal knowledge repo, or a repo-specific
  README or docs folder).

**Every follow-up ticket goes through the `ticket` skill, never a hand-written `gh issue create`.**
Copying its body format is not enough. The skill is what sets Status, Priority, Risk, and Issue
Type on the board and reads them back. A ticket written by hand lands with the right labels and
an empty board, which is how `YaleSites-Internal#1870` shipped without Priority or Size on
2026-10-05.

If the brief's follow-ups section is empty, skip this step without comment. Do not go hunting
for follow-up work the audit did not surface.


## Step 6: Decide approve vs. request changes

**On a board review, the ruling is already made.** `answers.json` carries one `verdicts` entry per
PR (`references/review-board.md` Step R3): `approve`, `changes`, or `comment` (a decision still
pending, posted as a comment). Post exactly that. Do not ask again, and do not play it back for a
confirmation: the board's last page showed the reviewer every ruling and what sending would post,
and finishing the board is finishing the review.

**On the chat fallback,** ask the user directly if it isn't obvious from their feedback: is this
ready to approve, or does it need another pass?

**The event has to match the body.** Developers, and the Claude sessions they review with, treat
an approval as "done, merge it" and do not dig through its body for work. Developer Claude
sessions pick up work from the `needs work` label, and only request changes puts it there (Step
8). An approval lands `ready to merge` instead, so any edits in its body never get seen.
Confirmed on `component-library-twig#751`, 2026-09-28: the review said "Approving," listed
before-merge edits, and landed `pass functional review` + `ready to merge`. The developer's
Claude never saw the edits.

| What the feedback contains | Event |
|---|---|
| Nothing, or only items the dev can skip and still merge | **Approve** |
| Anything the reviewer expects changed before merge, even one small edit | **Request changes** |

When the user says "approve" but the composed body still carries a before-merge edit, stop and
say so before posting. On a board review, check every PR ruled `approve` or `comment` (a comment
is not a changes request either, so an edit in it is lost the same way). The edit can come from:

- a free-text answer ("Something else" always rules `comment`, whatever it says) or a note;
- the reviewer's own read (`ownRead`), or a pin, box, or comment on the board (`markups`), which
  the inferred ruling never reads;
- an option answer whose `verdict` is `changes`, on a PR whose entry has `inferred: false`, since
  the reviewer's manual ruling replaced what that answer pointed to.

That mismatch is the only reason to ask after the board. Offer the two honest options: request changes with those items as the
blocking list, or downgrade them to genuinely optional (or to a follow-up ticket) and approve.
Do not pick for them, and do not soften the wording to make an approval fit.

A request-changes review for a few small edits is normal and not a harsh verdict. Say so in the
TL;DR ("Requesting changes: four small doc edits, then this is good to go.") so the developer
reads it as close, not rejected.

Whichever way it goes, format the `body` per "How this reads on GitHub" above: TL;DR first, blocking items visible, everything else in named `<details>` blocks.

### Preflight: pick the write path once

Everything posted in Steps 6, 8, and 9 goes through the same path, so decide it here rather than
per call:

```bash
gh auth status
```

| Result | Path |
|---|---|
| Logged in, scopes include `repo` | **Use `gh`.** The normal path, and everything below assumes it. |
| `gh` not found, not logged in, or no `repo` scope | **Fall back to the GitHub connector**, using the alternate form given in each step. |

**Never try the connector first**, and never use it as a retry after a `gh` failure. `gh` is the
default whenever it is there. The fallback exists for one reason: someone who set Claude up from
the team wiki, which walks through connecting the GitHub *connector* and promises no terminal is
needed, should still be able to post a review. It is not a hedge against `gh` erroring, which
Step 9 triages instead.

**On the fallback path, say so and verify.** Tell the user you are posting through the connector
because `gh` is not set up, and that its token has an intermittent 403 write gap on these repos,
so they should expect you to confirm the review actually landed. Then actually confirm it, per
Step 9. A silently unposted review is the specific failure this whole arrangement exists to
avoid.

**Always pass the body as a file on stdin, never as a `-b` string.** Review bodies contain
backticks, `<details>` tags, and newlines. A double-quoted `-b` argument mangles the formatting
and can trigger command substitution on the backticks. Use a quoted heredoc every time:

**If approving:**

```bash
gh pr review NUMBER --repo yalesites-org/REPO --approve --body-file - <<'EOF'
TL;DR: approving. One optional note about the empty state.
...
EOF
```

An approval can be feedback-free. In that case drop `--body-file` entirely rather than piping an
empty body.

**If requesting changes:**

```bash
gh pr review NUMBER --repo yalesites-org/REPO --request-changes --body-file - <<'EOF'
TL;DR: requesting changes. Two blocking items, both about role gating.
...
EOF
```

`--request-changes` needs a body, so there is always something to pipe.

**Connector fallback:** `mcp__github__create_pull_request_review` with
`event: "APPROVE"` or `event: "REQUEST_CHANGES"` and the same composed body. The body text is
identical on either path, so compose it once before choosing.

Either way, update labels next (see Step 8).

**Why `gh` and not the GitHub connector:** the connector's token has an intermittent write gap on
these repos, a 403 "Permission Denied: Resource not accessible by personal access token," even
though it reads fine. `gh` is authenticated with `repo` scope and `pr-prereview` already
standardized on it for exactly this reason. Reads through the connector are fine. Writes go
through `gh`.

**Nobody can approve their own PR.** If the PR author is the person running this skill, `--approve`
fails with "Can not approve your own pull request." Post the same body with `--comment` instead,
tell the user the approval has to come from someone else, and still apply the Step 8 labels if
that is what they decided.

## Step 7: @-mention the assigned developer

Pull the assignee's GitHub login from the `gh pr view` output in Step 1 (`assignees[].login`) and include `@login` in the comment body so they get notified. If there's no assignee set, mention this to the user rather than silently skipping the notification, an unassigned PR about to get review feedback is itself worth flagging.

## Step 8: Update labels

Labels go through `gh api ... -X PUT`, which **replaces the entire label set**. So **fetch the PR's current labels first** (Step 1 already did) and compute the new full list, don't just send the labels you're adding or you'll wipe out everything else on the PR (type labels, epic links, etc.).

**Do not use `gh pr edit --add-label` / `--remove-label` here.** Removing and adding the same label in one call silently no-ops on that label: it comes back off the PR with no error. That is precisely this step's reconcile case, where a label like `pass functional review` is stripped with the rest of the review-state set and then added back for an approval, so the one label the approval depends on is the one that vanishes. Confirmed on `yalesites-project#1453`, 2026-08-12.

Rather than a simple remove-one/add-one swap, **reconcile the whole set of review-state labels** every time. A PR can arrive in an inconsistent state (e.g. still carrying `pass functional review` / `ready to merge` from an earlier pass that a fresh deep-dive now contradicts), so start by stripping *all* of these regardless of which are present, then add back only the ones that match the new outcome:

Review-state labels to strip before reapplying: `needs review`, `needs work`, `pass code review`, `pass functional review`, `pass design review`, `pass a11y review`, `ready to merge`, `ready to close`. Leave every other label (type, epic, milestone-linked, etc.) untouched.

**`needs-decision` and `follow-up` are not review-state labels.** Never strip them in the reconcile. Add one only for a block raised in Step 3b, and remove one only when this review resolved it (see "Open calls go on the record").

Strip only labels actually present on the PR, and never add one the repo does not define. The full set differs by repo: `pass a11y review` exists in `yalesites-project` and `component-library-twig` only, `pass design review` in `component-library-twig` only, and `ready to close` in `yalesites-project` only. `yale-ui-cl` defines `pass code review` and `pass functional review` and none of the others. `references/reviewer-roles.md` holds the confirmed matrix and the command to re-verify it.

### The "pass ___ review" label comes from dimension and repo together

Not from the repo alone. A pass label is a claim that a specific check happened, so it has to
match what the reviewer from Step 0 actually reviewed. Picking it from the repo is how a design
reviewer's approval ends up stamped `pass functional review`, with nothing on the PR recording
that design was what got checked.

**Scoped path.** Take the reviewer's dimensions from Step 0, map each to its label, and keep only
the labels the repo defines. The full matrix and its verification command live in
`references/reviewer-roles.md`; the short form:

| Dimension | Label | Defined in |
|---|---|---|
| `code` | `pass code review` | all five repos |
| `functional` | `pass functional review` | all five repos |
| `design` | `pass design review` | `component-library-twig` only |
| `a11y` | `pass a11y review` | `yalesites-project`, `component-library-twig` |
| `product` | none | recorded in the review body, not on a label |

A reviewer owning two dimensions that both have labels in this repo gets both. **Never apply a
label for a dimension the reviewer does not own**, and never one the repo does not define, since
Step 8's `PUT` creates a missing label instead of erroring.

**Unscoped path (Step 0 found no profile and no map entry).** Today's behavior exactly, from the
repo alone:

| Repo | Approval review label |
|---|---|
| `yalesites-project` | `pass functional review` |
| `atomic` | `pass functional review` |
| `tokens` | `pass functional review` |
| `component-library-twig` | `pass design review` |
| `yale-ui-cl` | `pass functional review` |

**When the reviewer's dimensions yield no label for this repo**, a design reviewer on a
`yalesites-project` PR or a product-only reviewer anywhere, apply no pass label. Say plainly
which dimension they own, that the repo defines no label for it, and ask before adding
`ready to merge`. Do not reach for `pass functional review` just to have something to apply: an
unlabeled honest approval beats a labeled false one.

| Outcome | Add back |
|---|---|
| Requesting changes | `needs work` |
| Approving (normal PR) | the reviewer's pass label(s) for this repo + `ready to merge` |
| Approving (demo/multidev-only PR) | the reviewer's pass label(s) for this repo + `ready to close`, but see below |
| Approving, no pass label matched this repo | `ready to merge` only, and only after asking |

**`yale-ui-cl` (UICL) needs two approvals before `ready to merge`.** Every UICL PR needs both
Michael's (`miketullo95`) and Dave's (`dblanken-yale`) approval before it can merge. So on a UICL
approval, `ready to merge` goes on only when this review is the **second** of those two. Before
computing the label set, check whether the other required approver already approved:

```bash
gh api repos/yalesites-org/yale-ui-cl/pulls/NUMBER/reviews --paginate \
  -q '.[] | select(.user.login == "OTHER_LOGIN") | select(.state != "COMMENTED") | .state' | tail -n 1
```

`OTHER_LOGIN` is whichever of the two the current `gh` user is not (`gh api user -q .login`).
With `--paginate`, `gh` runs the `-q` filter once per page, so the filter prints every matching
state and `tail -n 1` keeps the latest across all pages. Empty output means no review.

- **`APPROVED`:** this review is the second approval. Apply the pass label(s) + `ready to merge`
  as the table says.
- **Anything else** (empty output, `CHANGES_REQUESTED`, `DISMISSED`): this is the first approval.
  Submit the approval and apply the pass label(s), but leave `ready to merge` off and keep
  `needs review` on so the PR stays in the other reviewer's queue. Tell the user the PR is
  waiting on the other approval, by name.
- **The current user is neither of the two:** apply the pass label(s) only and leave
  `ready to merge` off. Their approval does not count toward the two.

Never apply `ready to merge` on a first approval, even if the PR already carries it from an
earlier pass: the strip-and-reapply above takes it off, and this check decides whether it comes
back. This applies to `yale-ui-cl` only; the other repos keep the single-approval table above.

**Open question, not settled here: whether one dimension's approval should still add
`ready to merge`.** Today it does, for everyone, and the table above keeps that unchanged on
purpose. But once a `pass design review` label means design and only design was checked, a lone
design approval marking a PR merge-ready is arguably claiming more than it should. That changes
what "approved" means on every PR, so it is a team-wide call for our lead developer rather than
something to settle inside this skill. Until it is settled, **behave as the table says and do not
improvise a stricter rule mid-review.** Tracked in
[yalesites-claude-plugins#30](https://github.com/yalesites-org/yalesites-claude-plugins/issues/30).

**`ready to close` only exists in `yalesites-project`.** `atomic`, `tokens`,
`component-library-twig` and `yale-ui-cl` do not have that label, and applying a label a repo does not define
either errors or silently creates it. For a demo-only PR in one of those three, apply the
repo's review label, leave `ready to merge` off, and tell the user the PR needs closing by
hand. A demo-only `yale-ui-cl` PR follows this too, and never gets `ready to merge` from the
two-approval check. This is not hypothetical: `component-library-twig` has a long-lived `DEMO ONLY, DO NOT
MERGE` PR open.

This matters in practice, a PR can look "ready to merge" on the label alone while a deep-dive turns up something the earlier pass missed. Reconciling the full set avoids leaving contradictory labels (e.g. `needs work` sitting next to `ready to merge`), and picking the wrong review label is an easy mistake to make once it depends on both the reviewer's dimensions and the repo's label set.

**Detecting a demo-only PR:** check the PR title (case-insensitive) for any of `MULTIDEV ONLY`, `DEMO ONLY`, `DO NOT MERGE`. These PRs aren't meant to ship, they're just for showing work on a multidev environment, so they get closed out instead of queued to merge.

Send the whole computed set, one `labels[]` flag per label, including every label you are
keeping:

```bash
gh api repos/yalesites-org/REPO/issues/NUMBER/labels -X PUT \
  -f "labels[]=pass functional review" \
  -f "labels[]=ready to merge" \
  -f "labels[]=type: feature" \
  -f "labels[]=epic: 1648"
```

Anything absent from that list comes off the PR, which is the whole point for the review-state
labels and a real hazard for everything else. There is no separate remove call.

Then **verify, don't assume.** Silent label failures are the reason this step is written this
way:

```bash
gh pr view NUMBER --repo yalesites-org/REPO --json labels -q '.labels[].name'
```

If something is missing, re-send the corrected full set rather than patching with
`gh pr edit --add-label`.

**Connector fallback:** `mcp__github__update_issue` with `owner`, `repo`, `issue_number` (the PR
number, PRs share the issue numbering), and the same recomputed `labels` array. That call is also
a full replacement, so the computed set is identical on either path and none of the reconcile
logic above changes. Verify afterwards either way.

One thing neither full-replace form will catch for you: **both happily create a label the repo
does not define.** `gh pr edit --add-label` would have errored with `'X' not found`, but `PUT` just makes
it. So the per-repo tables above are load-bearing here, not advisory: sending
`pass design review` to `yalesites-project`, or `ready to close` to `component-library-twig`,
silently litters a new label onto the repo instead of failing. Check the repo before sending.

## Step 9: Post it, and confirm it landed

Post any decision or follow-up blocks and resolution lines from Step 3b first, each as its own PR comment, then the review from Step 6, then the label update from Step 8.

`gh` writes with the CLI's own credentials, so the GitHub connector's 403 write gap does not
apply here. If a write does fail, read the error rather than retrying blindly:

| Error | What it means | What to do |
|---|---|---|
| `gh: Not Found` or `HTTP 404` | Wrong repo for that PR number, and the number exists in more than one repo | Re-confirm the repo with the user, do not guess |
| `Can not approve your own pull request` | The user authored it | Step 6's `--comment` fallback |
| Label set comes back wrong from Step 8's verify | A label was sent that the repo does not define, or the computed set dropped something | Step 8's per-repo tables, then re-send the corrected full set |
| `HTTP 401` / `gh auth status` shows no active account | The CLI is not authenticated | Switch to the connector fallback for this review, per Step 6's preflight. Offer `gh auth login -h github.com -s project,repo,read:org,workflow,gist` as the durable fix (never plain `gh auth login`, which resets scopes and drops `project`), but do not block the review on it |
| `403 Resource not accessible by personal access token` | You are on the connector fallback and hit its write gap | Do not retry. Show the user the drafted body and computed label set verbatim, and tell them `gh auth refresh -h github.com -s project,repo,read:org,workflow,gist` clears this permanently (`gh auth login -h github.com -s project,repo,read:org,workflow,gist` if `gh` is not logged in at all; never plain `gh auth login`, which drops `project`) |
| Anything else | Unclear | Show the user the drafted body and label plan verbatim so nothing is lost, then ask |

**On the connector fallback path, confirm the review landed before reporting success**, because
this is the path with a history of silent write failures:

```bash
gh pr view NUMBER --repo yalesites-org/REPO --json reviews -q '.reviews[-1].state'
```

If `gh` is missing entirely, read it back with `mcp__github__get_pull_request_reviews` instead.
Either way, do not tell the user a review posted until something confirms it did.

Whatever happens, **never make the user redo the analysis.** Keep the composed review body and
the computed label set, and retry those exact artifacts once the cause is fixed.

## Step 9b: Check whether the linked ticket needs to catch up

This is exactly the moment tickets go stale, Step 2 may have surfaced a place where the diff and the issue's acceptance criteria diverge, and Step 3 resolved it in conversation with the user. If nothing writes that resolution back to the ticket, the next person who reads it sees the original ask, not what was actually decided.

On a board review, the call is already made: when Step 2 found a divergence, the packet asked
it as a question (update the ticket, comment on it, or leave it), so apply that answer through
`ticket-sync` without its own confirmation step.

Now that the review from Step 9 is posted, load the `ticket-sync` skill and hand it the linked issue from Step 1, the divergences found in Step 2, and how they were resolved, Step 3's conversation plus the final posted review body. It decides whether the resolution is worth a comment (context only) or an edit (scope/acceptance criteria actually changed), and, if the issue is a child ticket under an epic, whether the parent epic's `Scope` or `Child Tickets` section needs a matching update.

Non-blocking: it doesn't change the approve/request-changes call already made in Step 6, it just makes sure the ticket reflects it. Running this after Step 9 rather than before means the ticket never ends up reading as settled before the review that settled it actually posts.

## Step 10: Confirm back to the user

After posting, report: a link to the review/comment, the final approval state, the labels applied (and removed), who was @-mentioned, and whether Step 9b updated the linked ticket. Keep it short, the user was following along and doesn't need the whole analysis repeated.

**Say what this review did not cover.** If Step 0 scoped the run, close with the out-of-lane calls from Step 3b and who they are waiting on, plus which dimensions the PR still needs a pass from. That line is the difference between an approval read as partial and one read as final.

---

## Notes

- Multiple repos in scope means the same PR number can exist in more than one repo, always confirm which repo before acting if there's any doubt.
- **Two or more PRs in one prompt means `references/batch-mode.md`**, not this file run in a loop. Running the steps above once per PR re-asks the same questions in series and, worse, invites a single blanket ruling at the end. Batch mode exists to collapse the reading and the testing while keeping the approve or request-changes call one explicit ruling per unit of work.
- **GitHub writes prefer `gh`**, per Step 6's preflight, because the connector's token has an intermittent 403 write gap on these repos while reading fine. The connector stays a documented fallback for anyone who set Claude up from the team wiki and has no terminal tooling, and on that path the review must be read back and confirmed rather than assumed. Reads through the connector are fine on either path.
- Labels are a full-set `PUT` (Step 8), so always start from the PR's current labels, never an empty list. `gh pr edit --add-label/--remove-label` is not a safe substitute: removing and adding the same label in one call silently drops it.
- **An approval carries no to-do list.** If the body asks the developer to change anything before merge, the event is request changes, per Step 6. Approvals get read as "merge it," not read for edits.
- This skill performs real, user-visible GitHub actions (a review, a notification, label changes). When in doubt about approve vs. request-changes, or about scope-creep questions, ask rather than assume.
- The team's PR body format (e.g. `## [#1157 :: Title](url)`) is not a GitHub-recognized closing keyword (`Fixes #`, `Closes #`, etc.), so merged PRs do not auto-close their linked issue. Don't assume an issue is closed just because its PR merged, check or close it explicitly.
- **This skill is the only approval gate.** `pr-prereview` can move a PR backward to `needs work` and back again, but it can never set a `pass` label, `ready to merge`, or `ready to close`, and it never submits a review event. If a PR arrives already carrying an approval label, that came from a human, so treat it as a real prior sign-off rather than something to walk back silently.
- **A PR labeled `needs work` is out with the developer**, usually because the audit handed it back. Reviewing it now means reviewing something known to be mid-fix. Check the audit's comment on the PR first (it carries an `ys-prereview` HTML marker) and consider waiting for the fix.
- **If the same ticket number is open in more than one repo, they are one unit of work.** The brief lists siblings. Acceptance criteria are routinely split across repos, so approving one PR's coverage in isolation is how a half-implemented ticket gets signed off.
- If a brief looks thin or hedged, that is a signal about `pr-prereview`, not a reason to distrust the workflow. Worth mentioning to the user so the audit skill can be tightened.
- **Role scoping can only narrow the questions, never the guarantees.** An unrecognized reviewer gets the full ungated run, and Step 0 announces which way it went before anything else happens. A scoped review that silently asks less than the reviewer expected is the one failure mode of this feature, and saying the scope out loud once is what prevents it.
- **Out of lane means stated, not dropped.** Every held call the brief raised either gets asked or gets named with its owner. A call that disappears because nobody's profile claimed it is worse than one asked of the wrong person.
- **`references/reviewer-roles.md` is the part of this that goes stale.** It carries the login-to-dimensions map and the confirmed dimension-to-label matrix, and both change as the team and the repos' label sets change. Handles in it are confirmed with the person, never inferred from org membership or commit history.
- **A pass label is a claim that a check happened.** Step 8 picks it from the reviewer's dimensions and the repo's label set together, and applies none when they do not intersect. Reaching for a label the repo happens to define, to avoid an unlabeled approval, is the specific bug that made role scoping necessary.
