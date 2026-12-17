# Phase 9: Visreg Site Pages Build-Out (Runs After a Feature Release Ships)

Visual regression has two halves. Storybook stories ship with each feature. The pages on the visreg site (`/blocks-for-visreg/...` and the shared `/content-types/...` content on `yalesites-platform`'s `dev` environment) can only show a feature once the release is live there, so their tickets wait in `Blocked` in the next release milestone. Nothing else in the release cycle picks them up again. This phase does: it finds every visreg page ticket the release just unblocked, checks the release for shipped changes no visreg page covers, plans the page work, and hands the plan to a build session.

**Why `dev` needs care.** `dev` is the visreg baseline, and every PR multidev clones its database. Anything left on `dev` shows up on every PR site and in every baseline. A November 2026 test run left about 550 junk nodes there. So this phase plans first, gets the plan approved, and only then builds, with nothing on `dev` beyond what the plan names.

**Hard rules.**

- Plan before building. Steps 1 to 3 are read-only. Step 4 builds only what the approved plan names.
- Start Step 4 only after production and `dev` both run the release (the Gin toolbar's version bar, as in Phase 8's gate) and `dev` is free of leftover test content.
- Log in as your own account, never uid 1: `terminus drush yalesites-platform.dev -- uli --name=<your-netid>` (the same rule as Phase 8's "Shoot as a platform admin, not user 1").
- Every page follows the visreg conventions: a one-column Page under `/blocks-for-visreg/<slug>` (or shared content under `/content-types/...`), published, linked from the `/blocks-for-visreg` index, with a heading per example that says what it shows.
- No scratch nodes, terms, media, or users beyond what the plan names. A Layout Builder visit that leaves an unsaved draft gets discarded at `/node/<nid>/layout` before moving on.
- Ticket comments and status changes wait for approval in chat, like every other board write in this skill.

## Step 1: Inventory the visreg page tickets

Search `yalesites-org/YaleSites-Internal` for open tickets whose title starts with `Visreg:`, `Visual regression:`, or ends in `: Visreg site pages`, plus any ticket whose machine block says `phase: visreg-site`. Keep the ones that change content on the visreg site. Storybook-only tickets (`phase: visreg`, Chromatic stories) belong to the developer and stay out of this phase.

For each ticket, read what it waits for (a feature ticket, an RC fix, a PR, or "the release") and check that it shipped, with Phase 7's Step 4 method. Phase 9 runs after feature releases only. A ticket unblocked by a hotfix waits for the next feature release's run, which counts the hotfix as shipped. Sort them into:

- **Ready:** what it waits for is on `master` and deployed
- **Still blocked:** it waits for a later release. Leave it in `Blocked`
- **Not blocked at all:** content repairs on `dev` that never waited for anything (a broken block, a dead embed). Fold them in

The router only promotes visreg-site tickets that are phase children with a feature parent. Standalone `Visreg:` tickets, raised from PR reviews and RC fixes, have no parent, so the router never moves them out of `Blocked`. This step is the only thing that does. Note any ready ticket whose machine block names the wrong phase, so it can be fixed.

## Step 2: Find what shipped with no visreg page

Walk the release's features and RC fixes from Phase 1. For each one that changes what a visitor sees, check whether a Step 1 ticket covers it or whether it already shows on an existing visreg page without any content change (a restyle of something already on a page needs no ticket, just a new baseline). List what is left as gaps. Admin-only changes (authoring forms, Layout Builder UI) are not visreg page work.

Offer each gap as a ticket through the `ticket` skill. Do not create them without approval.

## Step 3: Write the build plan

One markdown plan, per page: the path, new or edited, what it shows, which ticket(s) it closes, and the content it needs (nodes, terms, media). Order it:

1. Repairs to existing visreg content
2. Edits that add examples to existing pages
3. New block pages
4. Shared content under `/content-types`
5. Anything that needs new test posts, terms or events, since those also show up in every listing on the site

Also list what the build needs outside `dev`. A new `/blocks-for-visreg/<slug>` page gets no screenshot until `yalesites-org/yalesites-automated-tests` has a spec for that slug, and that is developer work: list the specs needed and who owns them, do not write them here. Flag any example that changes by date (a "Today" highlight, a calendar month), since it will diff on every run until it is masked or pinned.

Show the plan to the user and get approval. If it holds four or more calls, put them on a review board.

## Step 4: Build

Hand the approved plan to a build session, or build it here with the `yalesites-page-build` Layout Builder recipes, pointed at `dev` instead of yalesites.yale.edu. On `dev`, save each page as Published and edit an already published page in place, with no forward draft: this overrides page-build's draft-only save, since every visreg page must be published. Before the first change, record the count and the newest ID of nodes, taxonomy terms, media and users on `dev`. After the last, confirm the only new nodes, terms, media and users are the ones the plan named. Then check each page logged out: it returns `200`, shows every example the plan named, and is linked from the index.

## Step 5: Baselines and close-out

Run the `Visual regression (A/B)` workflow in `yalesites-automated-tests` with `dev` as the baseline and a current multidev as the comparison, and confirm the new examples appear in the captures for every page that already has a spec. A new `/blocks-for-visreg/<slug>` page has no spec yet (Step 3), so it gets no capture: check it logged out as in Step 4, close its ticket anyway, and list its spec as owed in Step 6. For each ticket, draft a comment with the page path and the section position of each example (most of these tickets ask for it), show the batch, and only after approval post the comments and close the tickets. Close them here rather than moving them to `Done`: Phase 7 only closes `Done` tickets it can trace to a shipped PR, and these tickets have none, so they would pile up in its "Need your call" bucket.

## Step 6: Report back

- Tickets built, with page paths
- Tickets still blocked, and the release each waits for
- Gaps found, and which became tickets
- Specs or masks owed in `yalesites-automated-tests`
- The `dev` node, term, media and user counts before and after, and confirmation nothing else was left behind

Mark Phase 9 `done` in the state file with the built and still-blocked counts in the note.
