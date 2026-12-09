---
name: yalesites-release-prep
description: "End-to-end release prep workflow for YaleSites. Covers: drafting GitHub release notes, writing supplementary documentation for the featured new feature, drafting the release email communication, updating the Current Issues & Fixes page on yalesites.yale.edu, adding Release Testing Steps to GitHub issues for QA, syncing the YaleSites knowledge base with any platform changes introduced in the release, reconciling the YaleSites Board after the release ships — verifying what actually made it into master, closing confirmed-shipped tickets that sit open in 'Done', and catching tickets left stuck in In progress or In review — and finishing the docs drafts that yalesites-docs-board and yalesites-page-build staged on yalesites.yale.edu: retaking their placeholder screenshots on the RC multidev, re-checking their copy against what actually landed, adding the pieces that only exist once the release is live, and publishing them, and after the release ships, planning and building the visual regression pages on the visreg site that the release unblocked. Use when it's time to plan or prepare for a release, when the RC multidev is up and the staged docs need their final screenshots, on release day to publish the staged docs, and again after a release goes out to clean up the board and build out the visreg pages."
---

# YaleSites Release Prep Skill

## Overview

This skill runs the full release workflow. Each phase produces a distinct deliverable. Jump to a specific phase if the others are already done.

**The numbering is not the running order.** Phases are numbered by deliverable, but they hang off two events: the **first RC cut** and the **release going out**.

| When | Phases |
|---|---|
| At the first RC cut | 1 (first draft), then 5 immediately |
| During the QA period | 2, 3, 4, 6, and 8 (verify and screenshots). Phase 2 includes taking the doc screenshots on the RC multidev once it is up |
| Right before the release goes out | 1 again (refresh), then hand 2, 3, 4 to the team to post and send. Staged docs drafts on yalesites.yale.edu wait for Phase 8 |
| After the release ships | 8 (publish), then 7, then 9 |

Phase 5 in particular is **not** a late-stage phase. Testers need their steps the moment the RC is cut, so it runs right after the first pass of Phase 1. Running it in numeric order means the steps land after QA has already started.

| Phase | Deliverable |
|-------|------------|
| 1. Release Notes | GitHub comment on the milestone's comms ticket (see "Where the notes go" below) |
| 2. Feature Documentation | New or updated page draft for yalesites.yale.edu |
| 3. Email Communication | Concise release announcement email |
| 4. Current Issues & Fixes | Updated version of the yalesites.yale.edu issues page |
| 5. QA Testing Steps | Release Testing Steps added to GitHub issues |
| 6. Knowledge Base Sync | Updated yalesites skill reference files reflecting platform changes |
| 7. Post-Release Reconciliation | Board cleaned up after the release ships: shipped tickets closed, the rest carried over, milestone closed |
| 8. Staged Docs Finalization and Publish | Every docs draft staged for this release re-verified against the RC, its screenshots taken, its release-only pieces added, and published once the release is live |
| 9. Visreg Site Pages Build-Out | The visreg page tickets this release unblocked, plus any shipped change with no visreg page, planned, approved, and built on `dev` |

---

## Before Starting

Confirm the following (if not already established):

1. **Which open PRs are included in this release?** (and which are excluded)
2. **What is the featured new feature?** — this drives the documentation phase
3. **Is the feature doc new or an addition to an existing page?** — ask if not obvious from the PR
4. **Is the Current Issues & Fixes page update needed this cycle?** — not always required
5. **Do you have the current content of the Current Issues & Fixes page?** — paste it in, since yalesites.yale.edu is blocked from direct fetch

Once the featured feature and the Current Issues question are settled, record them (see "Recording progress"). They are the two answers nothing else can read.

---

## Recording progress

The work dashboard shows a release prep board for each milestone: the phases, where each one stands, and what keeps it moving. Most of that it reads for itself, so **do not record what is already visible**: the release PR to `master` marks the RC cut and the ship, the comms ticket's checkboxes and the notes comment on it carry Phases 1 and 3, a "Release Testing Steps" body search covers Phase 5, the milestone's `Docs:` tickets and the docs board cover Phase 2, a commit touching the yalesites skill's `references/` covers Phase 6, and the milestone's open count covers Phase 7.

What it cannot read lives in one small state file per milestone, which this skill and the dashboard share:

```
~/.claude/yalesites/release-prep/<slug>.json
```

`<slug>` is the milestone title lowercased with every run of non-alphanumerics replaced by `-` and the ends trimmed: `12-01-26 Feature Release` becomes `12-01-26-feature-release`.

```json
{
  "milestone": "12-01-26 Feature Release",
  "phases": {
    "4": { "state": "done", "note": "Current Issues & Fixes page updated", "at": "2026-10-20T15:02:00Z", "by": "skill" }
  },
  "decisions": {
    "featuredFeature": { "value": "Office Hours block (YaleSites-Internal#1901)", "at": "2026-10-20T14:40:00Z", "by": "skill" },
    "currentIssuesNeeded": { "value": true, "at": "2026-10-20T14:40:00Z", "by": "skill" }
  },
  "updatedAt": "2026-10-20T15:02:00Z"
}
```

Rules:

- **Merge, never overwrite.** Read the file first; the dashboard writes the same file with `"by": "dashboard"` when Mike marks a phase or answers a question on the board. Replace only the key you are recording and bump `updatedAt`.
- **A phase mark is `done` or `skipped`, with a short `note`.** There is no `in_progress`: the dashboard infers that from the signals above. Mark `done` at the end of a phase, and `skipped` when a phase does not apply (a hotfix with no feature skips Phase 2; a release that does not touch Current Issues skips Phase 4, which the `currentIssuesNeeded: false` decision already says).
- **Decisions are the two answers from Before Starting.** `featuredFeature` is a short string naming the feature and its ticket. `currentIssuesNeeded` is `true` or `false`.
- **Signals win.** If the dashboard can see a phase is done, it shows done whatever the file says, so a stale mark never hides progress, and a missing mark never hides a finished phase. Record for the phases whose finish the signals cannot see: Phase 2 once the docs drafts are handed over, Phase 3 once the email is confirmed sent, Phase 4 once the page is updated, Phase 7 once the milestone is closed at zero, Phase 9 once the build is done.

One merge-write, safe to run with no file there yet:

```bash
python3 - "$HOME/.claude/yalesites/release-prep/12-01-26-feature-release.json" <<'EOF'
import json, os, sys, datetime
path = sys.argv[1]
state = {"milestone": "12-01-26 Feature Release", "phases": {}, "decisions": {}}
if os.path.exists(path):
    state = json.load(open(path))
now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
state.setdefault("phases", {})["4"] = {"state": "done", "note": "Current Issues & Fixes page updated", "at": now, "by": "skill"}
state["updatedAt"] = now
os.makedirs(os.path.dirname(path), exist_ok=True)
# write a temp file and rename it, so a crash mid-write never leaves an empty file
tmp = f"{path}.tmp"
with open(tmp, "w") as f:
    json.dump(state, f, indent=2)
os.replace(tmp, path)
EOF
```

Swap the `phases` line for a `decisions` one to record an answer:

```python
state.setdefault("decisions", {})["currentIssuesNeeded"] = {"value": True, "at": now, "by": "skill"}
```

---

## Phase 1: Release Notes (GitHub Comment)

**Run this phase at least twice.** The first pass, at the RC cut, produces the draft and unblocks Phase 5. The second pass, right before the release goes out, re-runs the same search to catch everything that landed during the QA period: bug fixes found in testing, late additions, and anything pulled from the release. Treat the first draft as provisional and diff it against the second pass rather than assuming it's still complete.

### Where the notes go

Each release has one comms ticket on its milestone in `yalesites-org/YaleSites-Internal`, titled `Web: Release notes, webpage, and email communication for YaleSites vX.Y.Z`, type Communications, with acceptance criteria in three checkbox groups: **Release notes draft**, **Release Notes webpage on yalesites.yale.edu**, and **Release email**. YaleSites-Internal#1485 is the model. Post each pass of the notes as a comment on that ticket, with the `<!-- yalesites:agent -->` block at the bottom, and tick the boxes as they are met. The ticket is where the page and the email are tracked too, and it is what the work dashboard reads to show Phases 1 and 3, so a draft posted anywhere else is a draft the board cannot see.

If the milestone has no comms ticket yet, create it first with the `ticket` skill, modelled on YaleSites-Internal#1485, and milestone it to the release.

### Finding what's in the release

1. Pull **closed PRs** from `yalesites-org/yalesites-project` sorted by `updated desc`
2. Find the most recent PR titled `Release v*` or `Release Update:*` — that's the last shipped release
3. Everything **merged after that date** is in the next release
4. Pull **open PRs** and cross-reference with the confirmed inclusion list

**Watch for hotfixes that skip the normal Release PR pattern.** Not every release ships through a `Release v*` PR — hotfixes can go straight to `master` as their own standalone PR (e.g. "Hotfix 1: 2.23.0"). These are real, versioned releases that won't turn up if you only search for the `Release v*`/`Release Update:*` naming pattern. When auditing "what's shipped since the last tracked release," also check for PRs merged directly to `master` in the relevant date range, not just PRs matching the release-title pattern.

**Don't trust a bundling/staging-branch PR's description as the complete manifest.** When a batch of fixes lands via an intermediate staging branch (e.g. "Bring in PRs held for after the X release"), other PRs can keep merging into that same staging branch *after* the bundling PR's description was written, and ride along in the eventual merge without ever being added to the list. Filtering strictly by base branch will structurally miss these. Cross-check the bundling PR's actual commit list, or the live GitHub Project board, rather than relying on its written body as ground truth.

**Filter rules:**
- Include only PRs where `merged_at` is set (not just `closed_at`)
- Exclude: "DEMO ONLY / DO NOT MERGE" titles, `chore(deps):` dependency bumps, internal-only tasks (migrations, CI fixes, etc.) that aren't user-facing
- Mark open PRs as in-flight until confirmed merged

### Categorizing changes

| Section | What goes here |
|---------|---------------|
| **Featured Feature** | The headline collaboration item — gets its own named section |
| **New Features & Enhancements** | New capabilities, design options, content type improvements |
| **Bug Fixes** | Fixes to existing behavior; navigation fixes belong here too |
| **PRs Included** | Bulleted list with linked PR numbers — no table (tables don't render reliably in GitHub comments) |

Internal tasks (migrations, CI work, dependency updates) are omitted from user-facing notes unless they have direct user impact.

### Format

The release notes comment is read by the whole community, and it is the least technical audience we write for. Per `../ticket/references/github-communication-format.md`: lead with a TL;DR, keep the Featured Feature visible, and collapse the longer lists (New Features & Enhancements, Bug Fixes, PRs Included) into named `<details>` blocks so the top of the comment stays short. Put the PR list as structured refs, the milestone, and the featured-feature issue in a closing `<!-- yalesites:agent -->` block as well, so a later release or sync pass can read them without parsing prose.

Write it per `../ticket/references/github-writing.md`: plain language, active voice, an 80-word TL;DR, and a 500-word budget on the visible layer. Lead each item with what changed for the reader, not with what the team did. "Galleries now accept alt text" beats "we implemented an alt-text field on the gallery paragraph." Check the draft with `python3 ../ticket/scripts/check-github-text.py notes.md --surface release-notes`.

```
## YaleSites v[X.X] in Collaboration with [Partner]
  — OR —
## YaleSites v[X.X]: [Descriptive Theme]

**TL;DR:** [One or two sentences: the release theme plus headline counts, e.g. "One featured feature (X), 6 enhancements, 11 bug fixes." Plain language.]

[Intro paragraph — collaboration callout + overview of the release]

---

### 📚 [Featured Feature Name]
[2–3 sentences. Lead with user benefit. Credit the collaboration.]

---

<details>
<summary><b>✨ New Features & Enhancements</b></summary>

- **Feature name** — Plain-English description of what changed and why it matters.

</details>

<details>
<summary><b>🐛 Bug Fixes</b></summary>

- **Fix name** — Plain English: what broke, what's fixed.

</details>

<details>
<summary><b>PRs Included</b></summary>

- [#XXXX](https://github.com/yalesites-org/yalesites-project/pull/XXXX) — One-line summary

</details>
```

Keep the bulleted list inside "PRs Included" (not a table) — the no-table rule still applies inside a `<details>` block in a comment.

### Voice & tone
- Write for non-technical users first: site owners, content editors, department admins
- Lead with user benefit, not technical implementation
- Warm and collegial — this is a community announcement, not a changelog
- Bug fix descriptions should name the symptom ("a site's custom branding name could revert to..."), not the cause

### Version numbering
Announcement title uses short form: v2.22.0 in code → "v2.22" in title. URL slug drops dots: v2.22 → `v222`.

---

## Phase 2: Feature Documentation

### Determine the doc type
**Is this a brand new documentation page, or an addition to an existing one?**

- **New page** — Draft a full standalone page following the YaleSites documentation style
- **Addition** — Paste in the current page content; draft the new section to insert

### Structure for a new documentation page

```
# [Feature Name]

## Overview
[1–2 sentences: what this feature does and who it's for]

## How to use it
[Step-by-step instructions written for a content editor, not a developer]

## [Optional: Use cases / examples]
[When would you use this? What does it enable?]

## [Optional: Notes / Limitations]
[Anything the user should know that isn't obvious]
```

### Voice & tone for docs
- Write for a content editor who has never seen this feature
- Use plain English; avoid Drupal jargon where possible (e.g., "block" is fine, "config entity" is not)
- Steps should be numbered and scannable
- Reference Yale's web writing best practices: short sentences, active voice, front-load the key information

### Screenshots

Drafts carry two kinds of marker: `*[SCREENSHOT: ...]*` for a shot never taken (the common case, since `yalesites-web-content` defers them to the RC), and `*[SCREENSHOT (placeholder, PR multidev): ...]*` for a shot taken early on a PR multidev. During the QA period, once the RC multidev of the yalesites website is up (the URL pattern and where to find it are in `yalesites-web-content`, Step 4, Screenshots), take the missing ones and retake the placeholders there, following that skill's screenshot rules.

Then hand the shots over as a list: for each shot, the file, the page and the marker it replaces, the alt text from the marker, a caption, and the reminder to set the moderation state to **Draft** before **Save layout**, since on a published node the Layout Builder save can default to Published and would put the unreleased doc live. Ask the user whether to place them. If they say yes in chat, place them with `yalesites-page-build` Step 5b (Place screenshots), which uploads the media and saves each page as Draft. If not, the user places them. List what was taken, retaken, placed (with page-build's proof), handed to the user to place, and still owed in the Output. Never report a shot as placed that the agent did not place and check.

### Output
Save as `feature-doc-[feature-name]-draft.md` in the workspace folder, with a "screenshots" section listing what was taken, retaken, handed to the user to place, and still owed.

---

## Phase 3: Email Communication

The release email is a brief, friendly announcement sent to the YaleSites community. It highlights 2–3 of the most impactful new features — not a comprehensive list, and no bug fixes section. Bug fixes are acknowledged in passing in the closing line, which directs readers to the full release notes.

### Format

```
To: The YaleSites Community

[Opening line — one of two forms:]
  Collaboration release: "We're excited to share the latest YaleSites release, which we developed in collaboration with [Partner] and their vendor partner, [Vendor]."
  General release: "We're excited to share the latest YaleSites release, focused on [brief theme]."

What's new

* [Feature name] - [One to two sentences describing what it does and why it matters. Plain English, no jargon.]
* [Feature name] - [Same format. 2–3 bullets total — only the most impactful features.]

We encourage you to visit our Release Notes page for a full list of updates, including [brief mention of other categories, e.g. "enhancements to content creation and numerous bug fixes"].

Thank you for using YaleSites, and please continue to share your feedback on features you'd like to see next.

Best,
The YaleSites Team
```

### Key rules
- **2–3 feature bullets only** — be selective; this is not a comprehensive list
- **No bug fixes section** — mention them only in the closing paragraph as "numerous bug fixes"
- Feature format is `* Feature name - description` with a plain hyphen, not an em dash
- Feature names are not bolded in the bullet — just plain text followed by a hyphen
- The opening line establishes collaboration context (or theme) once — don't repeat it
- No subject line is needed in the draft; that's handled separately
- Closing paragraph always references the Release Notes page on yalesites.yale.edu

### Output
Save as `release-email-v[version]-draft.md` in the workspace folder.

---

## Phase 4: Current Issues & Fixes Page Update

The Current Issues & Fixes page (https://yalesites.yale.edu/continuous-improvement/current-issues-fixes) is a living document that lists known bugs and recently deployed fixes.

**Read the live page directly** rather than asking for a paste; `https://yalesites.yale.edu/continuous-improvement/current-issues-fixes` fetches fine.

**Check the "Last Updated" date against the release before trusting what you read.** A fetch can return a cached copy that is months out of date. This bit us on v2.26: a fetch returned the July 16 version of the page and was reported as "8 of 9 known issues are stale" when the page had in fact already been updated that morning. If the date is older than the release you're working on, re-fetch before drawing any conclusion, and say which date you saw.

### What changes in each release
1. **Remove** any bugs from the "known issues" list that were fixed in this release
2. **Add** the new bug fixes from this release to the "recent fixes" section
3. **Add** any newly discovered bugs that aren't yet fixed (confirm with the team)
4. **Archive or remove** older fixes that are no longer relevant to call out

### Format guidance
- Keep the "known issues" list honest and specific — vague entries erode trust
- Bug fix descriptions should match the plain-English phrasing used in the release notes for consistency
- Date each fix entry with the release version and approximate date
- Keep the page skimmable — short bullets, no paragraphs
- For a standalone hotfix summary (e.g. a quick post-release note of what got pushed), phrase each fix as "Fixed X where XYZ happened," and only include fixes that were actually user-facing and reported/noticed — leave out fixes for problems the release itself caused that no one flagged (no need to surface a bug nobody knew existed)

### Copy-paste into the Drupal WYSIWYG
When the output needs to be pasted directly into a Drupal WYSIWYG block form (CKEditor), don't hand over a markdown table — CKEditor treats pipe syntax as plain text, so the whole table lands in a single cell. Build a real HTML file instead (an actual `<table>` and `<ul>` list), open it in a browser, and copy from there — the browser copies the real HTML structure, so cells and bullets paste in correctly.

### Output
Save as `current-issues-fixes-v[version]-draft.md` in the workspace folder. This draft gets pasted into the CMS.

Record the answer to "needed this cycle?" as the `currentIssuesNeeded` decision as soon as it is given, and mark Phase 4 `done` once the page is updated (see "Recording progress"). The dashboard checks the live page for the version, but a hotfix note that names no version is invisible to it.

---

## Phase 5: QA Testing — Release Testing Steps (Run at the RC Cut)

This phase prepares GitHub issues for QA testing by adding a **Release Testing Steps** section to any issue that lacks clear, actionable testing instructions. Testers use the issues in `yalesites-org/YaleSites-Internal` as their checklist — this phase makes sure every issue is ready for them.

Only open issues on this release's milestone with a GitHub Project status of **"Done"** should be updated. `Done` means review is finished and the work is merged: to `develop`, to the release staging branch (`after-2260` and its successors), to an epic branch, or a hotfix to `master`. The ticket stays open until Phase 7 closes it after the release ships. The "Ready for Release (in dev)" status was retired on 2026-09-23 (YaleSites-Internal#1778).

**Important — the status isn't in the REST API.** GitHub Project status fields (including "Done") live on the Project board and are only reachable via GraphQL, so the GitHub MCP tools (`get_issue`, `search_issues`, `list_issues`) can't see or filter on them.

The **PR list from Phase 1 remains the source of truth.** Issues linked from those PRs should correspond to the open `Done` issues on the milestone. If there's any doubt, confirm before updating an issue.

Where `gh` is available, you can read the board directly as a cross-check rather than relying on the PR list alone:

```bash
gh project item-list 6 --owner yalesites-org --format json --limit 2000
```

Filter client-side for items whose Status is "Done", then keep only the open issues on the release milestone (`gh issue list --milestone "<milestone>" --state open`). `item-list` does not return an issue's open or closed state, so the milestone list supplies it. The board's **Release Testing** view shows a close match, minus anything labeled `non-testable`. Keep `--limit` above the board's item count, or the list is silently cut off. Treat a mismatch between that list and the Phase 1 PR list as a signal to ask, not as license to update issues the PR list didn't cover — nothing currently moves tickets to `Done` automatically, so the board can lag reality. See the `ticket` skill's `references/board-status.md` for the full field reference.

**Timing is the whole point of this phase.** Run it as soon as the first RC is cut, immediately after the first pass of Phase 1 confirms the PR list. Testers work the RC against these issues, so steps that arrive later than the RC are steps nobody used. If you reach this phase and QA is already underway, you are late: say so, and prioritise the issues still untested rather than working through the list in order.

### Step 1: Extract linked issues from PRs

Each PR in the release links to one or more issues in `yalesites-org/YaleSites-Internal`. Extract these from the PR body — they typically appear as GitHub issue URLs or `#XXXX` references near the top of the description.

Use `mcp__github__get_issue` on `yalesites-org/YaleSites-Internal` to fetch each issue.

### Step 2: Assess whether testing steps are needed

Read the issue description and acceptance criteria. Ask:

- Are there clear, step-by-step instructions a tester could follow right now?
- Do the steps reference a specific environment or URL the tester can actually access?
- Are the expected outcomes clearly stated?

If yes to all three — no action needed, move on.

If any are missing or vague — draft a **Release Testing Steps** section.

### Step 3: Draft the Release Testing Steps section

Write step-by-step testing instructions grounded in:
- The PR description's "Description of work" and "Functional testing steps"
- The issue's acceptance criteria
- What the feature or fix is supposed to do from a user perspective

**Format:**

```
## Release Testing Steps

**TL;DR:** [One line — what a tester is checking here, e.g. "Confirm the font-style setting saves and applies on the front end."]

1. [Concrete action — where to go, what to click, what to do]
2. [What to verify or observe]
3. [Edge case or secondary scenario if relevant]

**Expected result:** [What a passing test looks like in plain English]
```

Keep the numbered steps and the expected result visible — they are the tester's checklist, not detail to collapse. The TL;DR is the only thing added on top.

**Guidelines:**
- Write for a tester, not a developer — use the admin UI path, not code references
- Be specific: "Go to Site Settings → Appearance → Font Style" beats "check the font setting"
- Each step should be a single action or observation
- Include the expected result at the end so the tester knows what "passing" looks like
- If the feature has multiple scenarios (e.g., a fix that should work for both inline and reusable blocks), cover each one
- For bug fixes, include a step that confirms the broken behavior no longer occurs

### Step 4: Update the issue

Use `mcp__github__update_issue` on `yalesites-org/YaleSites-Internal` to append the new section to the existing issue body. Preserve all existing content — only add the new section at the bottom.

Do not overwrite acceptance criteria or existing descriptions. The Release Testing Steps section is additive.

### Step 5: Report back

After processing all issues, report a summary:
- How many issues were updated with new testing steps
- How many already had sufficient steps (no action needed)
- Any issues where the PR description lacked enough detail to write confident testing steps (flag these for review)

---

## Phase 6: Knowledge Base Sync (Runs After Phase 1)

This phase keeps the YaleSites skill's reference files accurate. Every release may introduce new blocks, change field labels, add content type fields, modify settings options, or alter user roles — any of these can silently invalidate what's in the skill's references. This phase audits each PR and patches the affected reference files directly.

This phase can begin as soon as the PR list from Phase 1 is confirmed.

### Step 1: Audit the release for platform changes

For each PR in the release, read the PR description and any linked diffs to identify changes that affect the documented platform behavior. Look for:

| Change type | Where it affects |
|-------------|-----------------|
| New block added | `blocks-reference.md` |
| Block removed or deprecated | `blocks-reference.md` |
| Block field label changed | `blocks-reference.md` |
| New field option added to a block | `blocks-reference.md` |
| New paragraph type (accordion item, card, tile, etc.) | `paragraphs-reference.md` |
| Paragraph field label or option changed | `paragraphs-reference.md` |
| New content type field (Page, Post, Event, Resource, Person) | `content-types-reference.md` |
| Content type field label or behavior changed | `content-types-reference.md` |
| New Views filter, display, or module | `views-reference.md` |
| New sitewide setting or changed setting options | `settings-reference.md` |
| User role added, removed, or permission changed | `user-roles-reference.md` |
| Layout added/removed, Layout Builder region allow-list changed, or a platform limit relaxed (custom forms, text formats, media types, translations) | `yalesites-product` -> `migration-assessment/references/yalesites-target-model.md` |

**What does NOT require a knowledge base update:**
- Bug fixes that restore behavior already documented correctly
- Internal/dev tooling changes with no user-facing effect
- Dependency bumps with no behavior change
- Styling tweaks that don't change field labels or options

### Step 2: Read the affected reference files

For each reference file that needs updating, read its current contents from the yalesites skill's `references/` directory (available in the skill's context). Understand the existing structure before making changes — new entries should follow the same format as existing ones.

### Step 3: Draft the updates

For each change identified:

**New block:** Add a full entry following the existing block format — name, description, and a field table with Drupal field labels and notes. Mark it `✅` if fully documented or `⚠️` if field details are uncertain. Group it under the correct region (Banner Area, Main Content, etc.).

**Changed field label:** Update the field table row in-place. Note the old label in parentheses if the rename is recent enough that editors may still see the old term in staging environments.

**New field or option:** Add a new row to the relevant field table, or add the new option to the Notes column of the existing row.

**Removed block or field:** Remove the entry or row. If it may still appear on older sites, add a deprecation note instead of deleting.

**New paragraph type:** Add an entry under the correct parent block in `paragraphs-reference.md`, following the existing format.

**Settings or roles change:** Update the relevant section in `settings-reference.md` or `user-roles-reference.md` following existing formatting conventions.

### Step 4: Apply the updates

Edit the reference files directly. Preserve all existing content — only add, modify, or remove the specific entries identified in Step 3. Do not reformat unrelated sections.

### Step 5: Report back

After processing all PRs, report a summary:
- Which reference files were updated and what changed in each
- Any PRs where the description lacked enough detail to confidently update the references (flag for review — may need to inspect the actual Drupal config YAML or check a staging environment)
- Any changes that were skipped because they had no user-facing documentation impact

---

## Phase 7: Post-Release Board Reconciliation (Runs After the Release Ships)

Every other phase points forward at a release. This one runs **after** the RC is out, and it answers three questions:

1. Did the work sitting open in `Done` on this milestone actually ship?
2. Which of those tickets can close?
3. What got left behind in `In progress` / `In review` / `Blocked` that should have moved?

**Why this phase exists.** `Done` means merged, not released. A ticket moves to `Done` when its work merges, to `develop`, the release staging branch, or an epic branch, and it stays open on purpose: the board's "Auto-close issue" workflow is off, and the Board view shows only open tickets. So the open `Done` column is the list of work waiting on a release. This phase is the only thing that closes those tickets, once the release is out. The `Ready for Release (in dev)` status did this job before 2026-09-23 and is retired (YaleSites-Internal#1778). Milestones now say which release a ticket ships in.

**Hard rule: never close a ticket on the strength of its board status alone.** `Done` is set by hand today, so it can run ahead of the code. Every close must be backed by a merge commit verified to be an ancestor of `master`.

### Step 1: Establish what actually shipped

Find the release PR(s) merged to `master`. **Check for hotfixes too** — they ship straight to `master` as standalone PRs and won't match the `Release v*` pattern (same trap as Phase 1).

```bash
gh pr list --repo yalesites-org/yalesites-project --base master --state merged --limit 10 \
  --json number,title,mergedAt,mergeCommit \
  --jq '.[] | "\(.number)\t\(.mergedAt)\t\(.title)"'
```

Confirm with the user which of these is *the* release being reconciled, and note its merge timestamp. Anything merged to `develop` after that timestamp is in the *next* release and must not be touched.

**Scope the run by milestone.** Milestones in `YaleSites-Internal` map to releases (`09-17-26 Feature Release` is v2.26.0), which is far more tractable than reconciling the whole `Done` column at once. Treat the milestone as a good but not perfect source of truth — it's set by hand, so a ticket can be in the wrong one.

```bash
gh api repos/yalesites-org/YaleSites-Internal/milestones --paginate -X GET -f state=all -f per_page=100 \
  --jq '.[] | "\(.number)\t\(.title)\topen=\(.open_issues) closed=\(.closed_issues)\tdue=\(.due_on)"'

gh issue list --repo yalesites-org/YaleSites-Internal --milestone "09-17-26 Feature Release" \
  --state all --limit 300 --json number,title,state,labels,issueType > milestone.json
```

Because the milestone can be wrong in either direction, the buckets in Step 5 still decide the outcome. A ticket in the milestone whose code isn't in `master` does not close, and a ticket outside the milestone whose code *is* in `master` is still worth reporting.

**Milestone scoping has one structural blind spot: tickets with no milestone at all.** They can never appear in a milestone-scoped run, so a purely milestone-scoped Phase 7 skips them every release, forever. This is not hypothetical. After the v2.26.0 run closed its milestone cleanly at zero open, 22 open tickets were still sitting in `Ready for Release (in dev)` (today, open `Done`) with no milestone, 10 of them shipped children of a single parent. Step 8 sweeps for these, and it is not optional.

Then make sure the local checkout can answer ancestry questions. The `yalesites-project` clone usually tracks `develop` only, so `master` may not exist as a remote-tracking ref:

```bash
git fetch origin master:refs/remotes/origin/master develop:refs/remotes/origin/develop
```

### Step 2: Pull the board

```bash
gh project item-list 6 --owner yalesites-org --format json --limit 2000 > board.json
jq -r '.items | length' board.json
jq -r '.items | group_by(.status)[] | "\(.[0].status // "(none)"): \(length)"' board.json
```

**Set the limit well above the real item count and check what you got.** `gh` truncates silently at `--limit`, with no warning. The board was 667 items in September 2026 and grows every release, so a stale limit drops the overflow without telling you. Print the length and confirm it is under the limit before trusting anything downstream.

**Capture each item's node `id` while you are here.** Step 6 needs it for bucket C, and re-deriving it later costs a second full board pull:

```bash
jq -r '.items[] | select(.content.repository=="yalesites-org/YaleSites-Internal")
  | "\(.content.number)\t\(.id)"' board.json > itemids.tsv
```

Print the status distribution first and show it to the user. `Done` holds closed tickets from every past release too, so the count alone means little. The working set is the open `Done` tickets on this milestone. If that is in the hundreds, say so up front — a 200-item confirmation list is not reviewable.

Each item carries everything needed for the join, no second lookup required:

`item-list` does not return an issue's open or closed state, so join the board against `milestone.json` from Step 1:

```bash
jq -r '.items[] | select(.status=="Done") | .content.number' board.json | sort -u > done.txt
jq -r '.[] | select(.state=="OPEN") | .number' milestone.json | sort -u > open.txt
comm -12 done.txt open.txt   # open Done tickets on this milestone: the working set
```

### Step 3: Build the PR index in bulk

**Budget the GraphQL calls before you start, because the reads are what break this phase, not the writes.** `gh pr list`, `gh issue list` and `gh project item-list` all go through GraphQL and are expensive in proportion to how many records they return. Three `gh pr list` pulls plus two full board pulls is enough to exhaust the hourly GraphQL quota on its own, and once it is gone every mutation in Step 6 fails too.

Two things make this worse than it sounds:

- **`gh api rate_limit` under-reports it.** When the quota is blown, `graphql` can still read `5000/5000 remaining` while every call returns `API rate limit exceeded`. Do not pace against that number, because it is not telling you the truth.
- **It clears on the hour, not in seconds.** This is not a short abuse-detection cooldown you can retry past. Check `core`'s `reset_in` for the real hour boundary, since both windows share it.

So: do every bulk read **once**, write the JSON to disk, and join from the files. Never re-pull a list you already have. If you need a single item later, query that one item rather than re-listing the board.

Do **not** search per issue. One search per item across 150+ items is slow and rate-limited. Pull merged PRs once per repo and join locally:

```bash
for repo in yalesites-project atomic component-library-twig; do
  gh pr list --repo yalesites-org/$repo --state merged --limit 400 \
    --json number,title,baseRefName,mergedAt,mergeCommit > prs-$repo.json
done
```

The team's PR titles start with the issue number, in **two conventions** — `1518: Section Color: ...` and the older `#1232 :: Bug: Site-Wide Alert ...`. Match both or you will miss roughly one in ten:

```bash
jq -r '.[] | select(.title|test("^#?[0-9]{3,4} *(:|::)")) | "\(.title|capture("^#?(?<n>[0-9]+)").n)\t\(.number)\t\(.mergeCommit.oid)\t\(.baseRefName)"' prs-yalesites-project.json
```

For board items with no title match, fall back to the issue timeline, which gives real linkage rather than full-text guessing:

```bash
gh api repos/yalesites-org/YaleSites-Internal/issues/NNNN/timeline \
  --jq '.[] | select(.event=="cross-referenced") | .source.issue
        | select(.pull_request) | "\(.number)\t\(.state)\t\(.title)"'
```

**Two search traps, both confirmed live:**

- **Never full-text search a bare issue number.** `gh search prs "1518"` returns `yalesites-project#1518` (an unrelated dependabot PR that merely shares the number), every PR in the epic that mentions 1518, and `YALB-1518` from 2022. Use `--match title` at minimum, and prefer the bulk join above.
- **Timeline cross-references include issue→issue mentions.** Filter on `select(.pull_request)` or you'll treat sibling tickets as PRs.

### Step 4: Verify each item actually shipped

Ship verification keys on the **`yalesites-project`** PR wherever one exists. A merged `atomic` or `component-library-twig` PR on its own proves nothing, because those reach production only through a version bump.

**For tickets whose only PRs are in `atomic` or `component-library-twig`, walk the release chain.** It is three hops, and each one is a pin you can read out of `master`:

```bash
# hop 1: which atomic release does master pin?
git show origin/master:web/profiles/custom/yalesites_profile/composer.json | grep atomic
# -> "yalesites-org/atomic": "1.84.0"   (tags are prefixed: v1.84.0)

# hop 2: which component-library-twig version is inside that atomic release?
# package.json only gives a caret range, so read the lock file for the resolved version
gh api "repos/yalesites-org/atomic/contents/package-lock.json?ref=v1.84.0" --jq .content \
  | base64 -d | python3 -c "import json,sys; d=json.load(sys.stdin)['packages']; print(d['node_modules/@yalesites-org/component-library-twig']['version'])"
# -> 1.85.0
```

Then a satellite PR shipped if its merge commit is contained in that release's tag:

```bash
gh api repos/yalesites-org/atomic/compare/v1.84.0...<mergeCommit> --jq '.status'
gh api repos/yalesites-org/component-library-twig/compare/v1.85.0...<mergeCommit> --jq '.status'
```

Read the status the same way in both directions: `behind` or `identical` means the merge commit is contained in that tag, so it shipped. `ahead` or `diverged` means it did not.

Note the version skew is real and not a mistake: atomic 1.84.0 carries CLT 1.85.0. Never assume the two track each other, and never compare a CLT commit against an atomic tag.

Locally, read all three exit codes. `--is-ancestor` returns `0` for shipped, `1` for genuinely not shipped, and `128` when the object isn't in the clone at all. A bare `&& echo shipped || echo not-shipped` collapses `128` into `1` and reports a shipped-but-unfetched commit as not shipped, which is the one mistake this phase exists to avoid:

```bash
git merge-base --is-ancestor <mergeCommit> origin/master
case $? in
  0) echo shipped ;;
  1) echo not-shipped ;;
  *) echo unknown-locally ;;   # 128: SHA not in this clone, fall through to the compare API
esac
```

A missing SHA is common here, because commits that only ever lived on a feature or epic branch are exactly the population this phase reconciles. On `unknown-locally`, either fetch the commit or ask the compare API — `behind` or `identical` means shipped, `ahead` or `diverged` means not:

```bash
gh api repos/yalesites-org/yalesites-project/compare/master...<mergeCommit> --jq '.status'
```

**Merging is not shipping.** A PR can be `MERGED` and still be nowhere near production, because it merged into an epic or staging branch rather than `develop`. Real example: `yalesites-project#1508` is merged, its ticket #1518 sat on the board as merged-but-unreleased, and its merge commit is `diverged` from `master` — it went into `1616-section-color-parity` and is waiting on the epic PR. Always check `baseRefName` alongside ancestry, and treat a non-`develop`/non-`master` base as not shipped no matter what the board says.

### Step 5: Bucket the results

| Bucket | Condition | Action |
|---|---|---|
| **A — Confirmed shipped** | Open in `Done`, and the ticket's ship-verifying PR is in `master` — the `yalesites-project` PR where one exists, otherwise a satellite PR confirmed through the release chain in Step 4 | Eligible to close |
| **B — Not shipped** | Open in `Done`, but merged to an epic/staging branch, or merged to `develop` after the RC cut | Leave open in `Done`. Merged work stays `Done` while its branch makes its way to `master`; do not move it back to `In review`. It closes in the run for the release that ships it |
| **C — Stragglers** | Board says `In progress` / `In review` / `Blocked` / `To Do`, but a linked PR *is* in `master` | Propose `Done` and close, flagged separately — these need a closer look than bucket A |
| **D — Undetermined** | No linked PR found, or the ticket has no code (docs, research, coordination) | Ask; never guess. A docs ticket whose `yalesites-docs-board` status reads `published` (Phase 8) is the exception: that status is its ship proof. Bucket it by its board status like a shipped code ticket: bucket A if it is open in `Done`, bucket C otherwise (`yalesites-docs-board` moves a docs ticket to `Done` once its approved draft is staged, so most land in A. Tickets staged before that rule, or built by hand, land in C and get the status write before closing) |

**`unknown-locally` is never bucket B.** A `128` from `--is-ancestor` says the SHA isn't in your clone, not that the code didn't ship. Resolve it with the compare API in Step 4 and bucket on that answer. If it still won't resolve, it's bucket D. Bucket B means the code was found and is genuinely not in `master`.

**Parents of any kind stay out of bucket A.** A parent with shipped children is not done until every child ships. Hold those back for explicit confirmation, listing which children shipped and which didn't.

**Do not key this check on the `epic` label.** Plenty of parents don't carry it. YaleSites-Internal #1396 is typed `Task`, has no `epic` label, and has 11 sub-issues; a label-only guard waved it straight into bucket A and closed it while its children stayed open. Check for actual sub-issues instead:

```bash
gh api graphql -f query='query($n:Int!){repository(owner:"yalesites-org",name:"YaleSites-Internal"){
  issue(number:$n){subIssues(first:50){totalCount nodes{number state}}}}}' -F n=NNNN \
  --jq '.data.repository.issue.subIssues | "\(.totalCount) sub-issues, \([.nodes[]|select(.state=="OPEN")]|length) still open"'
```

Any non-zero open-child count means the parent is not bucket A, whatever its label says.

### Step 6: Report, then confirm, then write

Show the user a report before touching anything:

```
## Post-release reconciliation — v[X.X.X]

**TL;DR:** [N] confirmed shipped and ready to close, [N] not actually shipped, [N] stragglers, [N] need your call.

### Confirmed shipped → close ([N])
- #NNNN [title] — yalesites-project#PPPP, in master as of [date]

### Open in Done, but not shipped ([N])
- #NNNN [title] — PR merged into [branch], not in master

### Stragglers — shipped but still show [status] ([N])
- #NNNN [title] (currently [status]) — yalesites-project#PPPP is in master

### Need your call ([N])
- #NNNN [title] — [why it couldn't be determined]
```

**Wait for explicit approval.** Ask per bucket, not per item, but do not write anything before the user says so. Buckets A and C get separate approvals — C is where a wrong move is most likely, because something kept those tickets out of `Done` in the first place.

Then write approved items one at a time. Bucket A tickets are already `Done`, so they only need closing. Bucket C tickets need the status write first. Read current status before writing, so the board's activity feed stays meaningful.

**Do not use `gh project item-edit --url` for a bulk run.** It resolves the item by paginating the entire board on every single call, so at 600+ items it is enormously expensive and will trip the GraphQL limit within the first few writes. It is fine for one-off use in the `ticket` skill; it is the wrong tool here.

Write the field directly instead, using the node ids you captured in Step 2. One cheap mutation per item, no lookup:

```bash
PROJ=PVT_kwDOA_XQ-s4A-PeJ
FIELD=PVTSSF_lADOA_XQ-s4A-PeJzgxtHE8   # Status
DONE=98236657                          # the "Done" option

MUT='mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(
  input:{projectId:$p,itemId:$i,fieldId:$f,value:{singleSelectOptionId:$o}}){projectV2Item{id}}}'

gh api graphql -f query="$MUT" -f p=$PROJ -f i=<item-id> -f f=$FIELD -f o=$DONE
```

`gh` needs the `project` scope, not just `read:project`. Re-read the ids rather than trusting those literals if a mutation 404s:

```bash
gh api graphql -f query='{organization(login:"yalesites-org"){projectV2(number:6){id
  field(name:"Status"){... on ProjectV2SingleSelectField{id options{id name}}}}}}'
```

**Use `-f`, not `-F`, for the option id.** `-F` type-coerces its value, so a numeric-looking option id like `98236657` is sent as an integer and the mutation fails with `Variable $o of type String! was provided invalid value`. `-f` sends it as the string the schema wants.

**Pace the writes and make the runner resumable.** Bulk writes, Projects v2 mutations especially, trip a secondary rate limit well before the documented quota. Space them roughly 3 seconds apart, back off for several minutes on a throttle rather than retrying tight, and record each completed issue to a log file so an interrupted run picks up exactly where it stopped instead of re-writing from the top.

**Close each issue yourself.** This phase is the only thing that closes a merged ticket, by design. The board's "Auto-close issue" workflow is off, because it would close tickets the moment they reach `Done`, before the release ships. Leave it off. Workflow `06-close-issue-when-done` is dormant too: it derives `const dryRun = '${{ github.event.inputs.dry_run }}' !== 'false'`, which is `true` on every non-`workflow_dispatch` event, and its `project_card: moved` trigger is Projects v1 only. Don't fix it into service, for the same reason.

So the issue stays open until you close it:

```bash
gh issue close <number> --repo yalesites-org/YaleSites-Internal
```

This matters past the one command. Step 7 will not let you close the milestone until it reads zero open, and on this phase's own calibration numbers that is ~110 issues that never close on their own. Pace the closes the same way as the status writes, and log each one so the run can resume.

**On failure, stop.** Any error (auth, scope, item not on the board) means report what was written, what wasn't, and what the error was. Don't retry in a loop, and don't fall back to labels here — a partially-applied bulk status change is worse than none, and the user needs to know exactly where it stopped.

### Step 7: Carry the rest over, then close the milestone

Closing bucket A out in Step 6 leaves every non-shipped ticket still sitting on the milestone of a release it didn't make. Left alone that milestone stops being a truthful record of what shipped, which matters because Step 1 scopes the whole phase by milestone. The phase would corrode its own input.

**Every past release milestone ends at zero open issues.** Check this before deciding you're done:

```bash
gh api repos/yalesites-org/YaleSites-Internal/milestones --paginate -X GET -f state=all -f per_page=100 \
  --jq '.[] | select(.title|test("Release")) | "\(.title)\topen=\(.open_issues)\tclosed=\(.closed_issues)\tstate=\(.state)"'
```

Split what remains by board status, because the two groups make different claims:

| Remaining status | Action | Why |
|---|---|---|
| `Done` (open, not shipped), `In review`, `In progress` | Move to the next release milestone | Actively in flight, so it lands in the next release |
| `To Do`, `Backlog`, `Blocked` | **Clear the milestone** | Never started. Carrying them forward asserts they're committed to the next release, which is a bigger claim than the board supports |
| No board item | Ask | Nothing to reason from |

```bash
# in flight -> next release
gh issue edit NNNN --repo yalesites-org/YaleSites-Internal --milestone "12-08-26 Feature Release"

# not started -> no milestone, back to the unpromised backlog
gh issue edit NNNN --repo yalesites-org/YaleSites-Internal --remove-milestone
```

Same rule as the status writes: **report the split, get approval per group, then write.** Do not carry tickets forward silently. A ticket quietly appearing in the next release is how a release plan grows without anyone deciding it should.

Once the milestone reads zero open, close it:

```bash
gh api -X PATCH repos/yalesites-org/YaleSites-Internal/milestones/<number> -f state=closed
```

If anything is still open, do not close it. A closed milestone holding open issues is the failure mode this step exists to prevent, and it already exists on the board (the `Drupal AI Migration` milestone is closed with 35 open issues).

### Step 8: Sweep the unmilestoned, then scope the straggler check

**First, sweep the tickets no milestone can reach.** Closing the milestone at zero open does not mean the release is reconciled, because unmilestoned work was never in scope to begin with. Run this after Step 7, every time:

```bash
gh project item-list 6 --owner yalesites-org --format json --limit 2000 > board.json
jq -r '.items[] | select(.status=="Done")
  | select(.content.repository=="yalesites-org/YaleSites-Internal")
  | .content.number' board.json |
while read n; do
  ms=$(gh api repos/yalesites-org/YaleSites-Internal/issues/$n --jq '[.milestone.title // "NONE", .state] | @tsv')
  case "$ms" in NONE*open*) echo "$n unmilestoned+open" ;; esac
done
```

Anything it finds goes through the same Step 4 verification as everything else. Do not move it on board status alone, and do not assume it belongs to the release you just shipped. Report it as its own group, since these tickets are usually orphaned rather than merely late.

Two patterns to expect, both seen in the v2.26.0 run:

- **Sub-issues that never inherited their parent's milestone.** #1396 was in the release milestone; all 11 of its children had none. Verify the children independently, because a shipped parent does not mean every child shipped: 10 of those 11 were in `master` and the 11th was not.
- **Work tracked outside the release cadence entirely**, like vendor builds and tooling spikes. These usually want their milestone left alone. Ask rather than assigning one.

**Second, keep the straggler check release-scoped**: items whose code shipped in this release but whose board status didn't follow. That's it.

Broader backlog problems — tickets with no acceptance criteria, missing board fields, native-type vs. type-label conflicts, tickets stale for months with no PR at all — belong to a planned `backlog-hygiene` skill, which audits the whole backlog read-only. It is not released yet, so don't re-implement those checks here and don't send the user off to invoke it. If the reconciliation surfaces a pile of them, list them in the report and say they're out of this phase's scope.

### Step 9: Report back

Once the milestone is closed at zero open and the Step 8 sweep is done, mark Phase 7 `done` in the state file (see "Recording progress"), with the closed and carried counts in the note. Then report:

- How many tickets were closed, how many moved to `Done` first (bucket C), and how many were left open
- How many carried to the next milestone, how many had their milestone cleared, and whether the milestone was closed
- Any item where the board and the code disagreed, since a repeat offender usually means a broken process rather than a one-off
- How many unmilestoned tickets the Step 8 sweep turned up, since a growing number there means tickets are being created outside the release cadence
- Whether workflow `02-pr-status-monitor` is still dormant. It is tracked in YaleSites-Internal #1753 (the shared inverted dry-run default) and #1385 (building its replacement), so report the state rather than filing anything new. Until it runs, tickets reach `Done` by hand, and bucket C stays large. Workflow `06-close-issue-when-done` is dormant too, and should stay that way for the reason given in Step 6; #1753 tracks it

### What a real run looks like

The first real run of this phase, against v2.26.0 (milestone `09-17-26 Feature Release`, 190 issues), to calibrate what to expect. It ran before `Ready for Release (in dev)` was retired, so "board said released" meant that status. Today the same bucket is open `Done` tickets:

| Bucket | Count |
|---|---|
| A — confirmed shipped, eligible to close | 111 |
| B — board said released, code not in `master` | 5 |
| C — shipped but open in another status | 5 |
| D — undetermined | 13 |
| Shipped, already closed, never on the board | 10 |
| In the milestone but not release-ready | 3 |

Those buckets resolved into 114 closed (bucket A plus the 3 genuinely stale stragglers) and 38 milestone edits: 5 to a hotfix milestone, 21 carried to the next release, 12 cleared back to no milestone. The milestone then closed at 154 closed, 0 open.

Then the Step 8 sweep found **22 more** open tickets in `Ready for Release (in dev)` (today, open `Done`) with no milestone, which the milestone-scoped run could never have seen. Ten were shipped children of #1396. Budget for that sweep; it is not a rounding error.

Four numbers worth carrying into the next run:

- **Bucket D is mostly noise.** 10 of its 13 were already closed and simply never on the board. Separate those out before presenting, or you hand the user a 13-item decision list where only 3 need a decision.
- **Bucket C is smaller than it looks, and half of it should not move.** Of 5 shipped-but-stuck items, 2 had open PRs still outstanding and were correctly in flight. "Shipped" at the commit level does not mean the ticket is done.
- **Bucket B clusters.** 4 of 5 were epic-branch work and 3 shared one branch. Report the branch, not five separate problems.
- **One bucket-A item was only resolvable by reading a PR's closing comment.** #1496's own PR was closed unmerged; a sibling PR fixed it and the developer said so in a comment. Neither ancestry nor title matching would have found that.

Expect the whole run to take well over an hour of wall clock, most of it waiting on GraphQL rate limits rather than doing work.

---

## Phase 8: Staged Docs Finalization and Publish (Runs Through the RC Period, Publishes After the Release Ships)

`yalesites-docs-board` and `yalesites-page-build` leave docs for a release sitting on yalesites.yale.edu as unpublished drafts: new nodes nobody outside the team can see, and forward drafts on pages that are still showing the old revision. They are built from merged code and PR multidevs weeks before the release, so each one carries loose ends on purpose: screenshot markers never taken or taken as placeholders, copy written against a branch that kept moving, and pieces that cannot exist on production until the release is live (a block, a design option, a setting value). This phase closes those loose ends and is the one place that clicks Publish.

**Two halves, two moments.** Steps 1 to 4 run during the QA period, as soon as the RC multidev is up, and can repeat whenever a new RC is cut. Step 5 runs after the release PR has merged to `master` and production reports the new version, and never before. Phase 7 follows it, because a published docs ticket is what Phase 7 closes.

**Hard rules.**

- Nothing is published until Step 5's gate passes and the user approves the batch in chat. The gate is production's own version, read from the Gin toolbar, not the release PR's merge state.
- Everything before Step 5 edits our own staged drafts only, with `yalesites-page-build`'s rules in full (its Step 3 row for editing our own draft in place, the exact-replace recipe, Save as Draft, the verify pass). Never the live revision, never a reusable block.
- Screenshots are taken here, approved on a review board, and then placed only when the user says so in chat, through `yalesites-page-build` Step 5b. Without that, the manifest is the hand-off and the user places them.
- Status changes go through `packet.py status`, so the work dashboard and Phase 7 can read them.
- The publish ticket is the one board item this phase writes, and every write to it waits for approval in chat: creating it or rewriting its checklist (Step 1), ticking rows (covered by Step 5's batch approval, which names it), and closing it (Step 6).

### Step 1: Inventory the staged drafts

The source is `yalesites-docs-board`'s status file, `~/.claude/yalesites/docs-board/status.json`, keyed by ticket ref. Take every entry in state `built` and keep the ones whose ticket sits on this release's milestone. A ticket that touches two pages has one entry per page, keyed with a suffix (`#1818-a`, `#1818-b`): the milestone lookup uses the bare issue number, and everything after it (the table, the Step 5 status write) keeps the full suffixed ref:

```bash
python3 - <<'EOF'
import json, os, subprocess
d = json.load(open(os.path.expanduser('~/.claude/yalesites/docs-board/status.json')))['tickets']
for ref, e in sorted(d.items()):
    if e.get('state') != 'built': continue
    repo, n = ref.split('#')
    n = n.split('-')[0]  # a ticket that touches two pages is keyed #1818-a, #1818-b
    ms = subprocess.run(['gh','issue','view',n,'-R',repo,'--json','milestone,state','--jq',r'"\(.milestone.title // "none") \(.state)"'], capture_output=True, text=True).stdout.strip()
    print(f"{ref}\t{ms}\t{e.get('packet')}\t{e.get('target')}\t{e.get('result')}\t{e.get('note','')}")
EOF
```

For each one, read the packet it came from (`~/.claude/yalesites/docs-board/packets/<packet>/<id>/`): `draft.md` (its "Notes for the editor" and "Built" sections), and the item's `notes` in `packet.json`. Build one table per ticket with:

| Column | Where it comes from |
|---|---|
| Node(s) and draft URL | `result.nid`, `result.url`. A list means one ticket touched several pages |
| Screenshots owed | Every `*[SCREENSHOT: ...]*` and `*[SCREENSHOT (placeholder, PR multidev): ...]*` marker still in `draft.md`, plus `notes` entries starting `Placeholder screenshot:` or `Screenshot owed:` |
| Copy to re-verify | The implementing PR(s) named in the ticket and draft, and every form label, option name, or path the copy quotes |
| Release-only pieces | Anything the notes defer to release day: "render at 1px until release day", "convert to Wrapped Image when the screenshots exist", a hub card on an index page, a cross-link from another page, a redirect or an unpublish of a replaced page |
| Shared nodes | Several tickets staged on one node (the sections page regularly holds three). Publish once, record it on every ticket |

A ticket in `built` whose milestone is a later release stays out of this run. Say so in the report rather than silently skipping it.

**One publish ticket per release.** The docs tickets themselves sit in `Done` once staged, so the board needs one item that says the release's docs are not live yet. After the table, search the release milestone for an open issue titled `Docs: Publish staged docs for <milestone>`. Show the user the checklist this run would write, and whether that means creating the ticket or rewriting an existing one, then wait for approval in chat before writing either. If none exists, create it through the `ticket` skill: Communications type, the release milestone, To Do, assigned to the docs owner (`miketullo95` today). The body is a TL;DR line, then one checklist row per ticket in the table, `- [ ] <owner/repo#N>: <page title> (node <nid>)`, with a shared node listed once under every ticket on it. If it already exists, rewrite the checklist from this run's table, but never untick a row: a row already ticked stays ticked, and a ticket whose entry is already `published` keeps a ticked row even though it is out of this run's `built` table. That covers a rerun after a Step 5 that stopped partway. Step 1 reruns on every new RC, so a ticket held or pulled from the release drops off the list instead of lingering on it (only unticked rows drop).

### Step 2: Re-verify the copy against the RC

The drafts were written from code that was merged at the time. Between then and the RC, a label can be renamed, an option added, a default flipped, or a PR pulled from the release. Phase 1's second pass is the list of what is actually in the release; use it, not the ticket's assumptions.

For each ticket:

1. Confirm the implementing PR(s) are in the release branch. For a `yalesites-project` PR, `git merge-base --is-ancestor <mergeCommit> origin/<release-branch>`, with the three exit codes read the way Phase 7 Step 4 reads them. Many docs tickets (a new block, a block option) are implemented only in `component-library-twig` or `atomic`, whose merge commits never appear in a `yalesites-project` clone, so ancestry returns `128` and the `yalesites-project` compare API cannot resolve them either. For those, walk Phase 7 Step 4's version-pin chain instead, reading hop 1 from `origin/<release-branch>` rather than `origin/master`, and compare the merge commit against the atomic or CLT tag that chain lands on. A PR that did not make the release means the draft documents something the release does not ship: hold that ticket, say so, and do not publish it in Step 5.
2. Re-check every quoted label and option against the release branch, the same way `yalesites-web-content` Step 2 did the first time (`git show origin/<release-branch>:<path>` for the form class, template, or config). Open the staged draft logged in (`/node/<nid>/latest` for a forward draft, `/node/<nid>` for a new node) and read the rendered text, so what you compare is what is actually staged, not `draft.md`'s memory of it.
3. Open the RC multidev (named after the release branch on the `yalesites-yale-edu` Pantheon site, listed in the release PR's "Environments ready for review" comment, see `yalesites-web-content`, Step 4, Screenshots) and walk the control the copy describes. A sentence that says where a setting lives, or what a choice is called, gets checked by looking, not by reading code.
4. Fix drift in the staged draft with `yalesites-page-build`'s exact-replace recipe, logged in to yalesites.yale.edu, and Save as Draft. Run the new sentences through `python3 ../ticket/scripts/check-github-text.py <draft.md> --surface page-draft` first, and update `draft.md` so it keeps matching the node. A change bigger than a sentence or two is a `yalesites-docs-board` round, not a quiet fix: put it back on a board.

Record what changed per ticket. "Verified, no drift" is a result too, and the report needs it.

### Step 3: Take the screenshots

Every marker from Step 1 gets taken on the RC multidev now, following the rules in `yalesites-web-content`, Step 4, Screenshots: block forms through `/node/<nid>/layout`, **Add block**, and the off-canvas modal on an existing page there; the control the text calls out circled and arrowed with the `run-code` snippet; rendered output at 1440 wide; a shot only where the words cannot carry it. A placeholder taken earlier on a PR multidev is retaken, not reused, because the PR multidev wears the visual regression banner and the RC does not. Phase 2's Screenshots step covers the same ground for the featured feature's doc: a shot it already took on this RC is not taken again, it goes in the manifest below.

Lessons from the 12-01-26 run:

- **Shoot as a platform admin, not user 1.** `terminus drush <site>.<rc-env> -- uli` logs in as user 1, who sees controls editors never see (Add Section to Library, Advanced Site Settings, Lock settings). Log in as the user's own account instead: find its uid with `terminus drush <site>.<rc-env> -- sqlq "SELECT uid FROM users_field_data WHERE name='<netid>'"`, then `uli --uid=<uid>`. No user is created and no credentials are typed.
- **Size each shot for the block it goes in.** A full-width Image block stretches the image to about 900px, so a crop narrower than about 450px comes out blurry. Crop to the control and a little context, and plan a Wrapped Image for small shots. A form shot stops below the circled control: crop off empty form below it.
- **Rendered layouts at 1440 wide.** A Two column (50/50) section stacks its columns below 1440px, on production too. Shoot whole-page renders at 1440.
- **Check a layout oddity at a wide window before you call it a bug.** Then read the block's settings: a two-item Callout with Alignment Left renders at content width and leaves the right part of the bar empty at any width. Alignment Center fills the bar.
- **Whole-page renders.** A Layout Builder preview carries editor chrome. When a shot needs the real page (a colored title area, a post layout), shoot an existing RC page that already has it, viewed as the page, not in Layout Builder. Never create a page on the RC for it: if no existing page shows it, list the shot as owed with the reason. Hide editor-only chrome (moderation control, Editoria11y toggle) in the browser for the shot. If the page title shows, offer a version with the heading swapped in the browser only.
- **Leave every Layout Builder visit clean.** Before the first Layout Builder visit, list the RC's `tempstore.shared.layout_builder%` rows in `key_value_expire` and save the list in the run folder. Cancel and **Discard changes** on each visit, and at the end list the rows again: only entries on the saved list may remain.

Save them in a run folder, `~/.claude/yalesites/release-prep/<release>/screenshots/<ticket>-<n>.png`, with a `manifest.md` beside them: one row per shot with the file, the ticket, the page and node, the marker text it replaces, the alt text from the marker, and a caption. Every shot gets a caption: 150 characters or fewer (the Image and Wrapped Image caption limit), telling the reader where to look or what to select. Keep alt text under 160 characters, where Editoria11y starts to flag it. Put the shots on a `pr-feedback` review board for approval: each retake as a before and after compare, plus a full-page mockup of the staged draft with the shot swapped in by the browser (for a Wrapped Image, build the theme's own `wrapped-image` markup in the page so the mockup shows the real float). The approved manifest is the hand-off, or the input to `yalesites-page-build` Step 5b when the user asks to have them placed. The markers come out of the copy at the same time. Carry Phase 2's reminder into the manifest: set the moderation state to **Draft** before **Save layout**, since on a published node the Layout Builder save can default to Published and would put the unreleased doc live.

A shot that cannot be taken yet (the RC lacks the feature, or it depends on a release-only piece from Step 4) stays on the list as owed, with the reason.

### Step 4: Add the release-only pieces

Some of what a draft needs does not exist on production until the release is live, and some of it only makes sense once the page is public. Split the Step 1 list in two:

| Do before publish, on the staged draft (RC period) | Do at publish time (Step 5) |
|---|---|
| Convert a Text block to the block the draft wanted once its image exists (Wrapped Image, Spotlight) | Set a value that production rejects until the release lands (a divider thickness, a design option the picker does not offer yet). Check it on the RC first so the step is one known edit |
| Any copy fix from Step 2 | A card for a new page on its index or hub page (Building with Blocks for a block page, the User Guide hub for a guide page): a forward draft on that page, published with the rest |
| | A cross-link from a related page, staged the same way |
| | Publish, redirect, and unpublish the old node when a draft replaces a page at a new URL (page-build Step 3, last row) |

Build the right-hand column as forward drafts during the RC period wherever production already allows it, so Step 5 is publishing and not building. Anything that truly needs the release on production is done in Step 5 on the staged draft, saved as Draft, verified, and then published with the batch.

### Step 5: Gate, approve, publish

**The gate.** Open yalesites.yale.edu logged in and read the Gin toolbar's "Live Site - <version>" bar. It must show the release's `yalesites_profile` version (the `chore: bump yalesites_profile to X` commit on the release PR). The release PR merged to `master` is not enough: Pantheon deploys after the merge, and a draft published into the old code shows a page that describes controls visitors cannot find. If the bar shows the old version, stop and wait.

**The list.** Show the user every ticket from Step 1 with its node(s), what Step 2 changed, which screenshots are placed and which are still owed, and the Step 4 pieces still to do at publish time. Tickets held in Step 2 are listed as held, with the reason. Then ask for approval of the batch in chat, and say in the same ask that each published ticket's row in the publish ticket gets ticked as it goes. Nothing publishes or gets ticked without it, and a held ticket stays unpublished even if the rest are approved. Mark any held ticket that shares a node with approved ones, and say whether its sections come out first or the whole node waits (sub-step 4 below).

**The publish.** In one logged-in browser (the `pw` wrapper from `yalesites-page-build`, Step 2, reusing the saved login or with the user doing CAS), per node:

1. Do the publish-time pieces from Step 4 on the staged draft, Save as Draft, and verify them on `/node/<nid>/latest` (or `/node/<nid>` for a new node).
2. Open the **Tasks** sidebar. It must read `Status: Draft` and offer **Publish**. Check **Use custom log message** and write `PUBLISH for <release>: <what> (<owner/repo#N>)`, then select **Publish**. The moderation control at the top of a draft page (**Change to: Published**, **Apply**) does the same thing without a log message, so prefer the sidebar.
3. Confirm: `/node/<nid>/revisions` shows the published revision as **Current revision**, the alias returns `200` logged out (`curl -s -o /dev/null -w "%{http_code}"`), and a phrase from the new copy appears in the logged-out fetch. For a forward draft, a phrase from the old copy that the draft removed must be gone.
4. A node shared by several tickets is published once; every ticket on it gets the status write. Publishing a node puts every ticket staged on it live, so a held ticket on a shared node needs handling first. If its sections stand apart from the others (its own blocks, its own heading), remove them from the staged draft in sub-step 1 with `yalesites-page-build`'s recipes, Save as Draft, and confirm on `/node/<nid>/latest` that none of its copy remains before publishing. Keep the removed copy in its `draft.md` so it can be restaged for the release it moves to, and leave that ticket in `built` with a note saying so. If its copy is woven into the other tickets' sections and cannot come out cleanly, hold the whole node, and list every ticket on it as held in the batch approval.
5. Publish the index-card, cross-link, and redirect drafts from Step 4 in the same pass, after the pages they point at.

Then record it, per ticket, using the full status-file ref (suffix included, so `#1818-a` and `#1818-b` each get their own `published`):

```bash
python3 <docs-board>/scripts/packet.py status <owner/repo#N> published --note "<what was published, what is still owed>"
```

Tick that ticket's row in the publish ticket as it goes, so the board shows progress if the batch stops partway.

Pace the publishes one at a time with the verify between them. A failure stops the batch: report what is published, what is not, and the error, and leave the rest in `built`.

### Step 6: Report back

- Per ticket: node(s), published URL, what Step 2 changed, screenshots placed and still owed, Step 4 pieces done and left
- Tickets held and why (PR pulled from the release, copy drift too big for a quiet fix, a shot that could not be taken)
- Anything found on a page that was out of scope (a stale neighbor section, a pre-existing Editoria11y alert), offered as follow-ups, not fixed in passing
- Once every row is ticked or listed as held, show the user the closing comment (each held ticket and the release it moves to) and close the publish ticket only after they approve it in chat. Leave it open, with the unticked rows, if the batch stopped partway
- Hand Phase 7 the list of published tickets with each one's board status, so bucket D does not ask about them and the ones not in `Done` go through bucket C's status write

---

## Phase 9: Visreg Site Pages Build-Out (Runs After the Release Ships)

Visual regression has two halves. Storybook stories ship with each feature. The pages on the visreg site (`/blocks-for-visreg/...` and the shared `/content-types/...` content on `yalesites-platform`'s `dev` environment) can only show a feature once the release is live there, so their tickets wait in `Blocked` in the next release milestone. Nothing else in the release cycle picks them up again. This phase does: it finds every visreg page ticket the release just unblocked, checks the release for shipped changes no visreg page covers, plans the page work, and hands the plan to a build session.

**Why `dev` needs care.** `dev` is the visreg baseline, and every PR multidev clones its database. Anything left on `dev` shows up on every PR site and in every baseline. A November 2026 test run left about 550 junk nodes there. So this phase plans first, gets the plan approved, and only then builds, with nothing on `dev` beyond what the plan names.

**Hard rules.**

- Plan before building. Steps 1 to 3 are read-only. Step 4 builds only what the approved plan names.
- Start Step 4 only after production and `dev` both run the release (the Gin toolbar's version bar, as in Phase 8's gate) and `dev` is free of leftover test content.
- Log in with `terminus drush yalesites-platform.dev -- uli --name=mt927`, never uid 1.
- Every page follows the visreg conventions: a one-column Page under `/blocks-for-visreg/<slug>` (or shared content under `/content-types/...`), published, linked from the `/blocks-for-visreg` index, with a heading per example that says what it shows.
- No scratch nodes, terms, media, or users beyond what the plan names. A Layout Builder visit that leaves an unsaved draft gets discarded at `/node/<nid>/layout` before moving on.
- Ticket comments and status changes wait for approval in chat, like every other board write in this skill.

### Step 1: Inventory the visreg page tickets

Search `yalesites-org/YaleSites-Internal` for open tickets whose title starts with `Visreg:`, `Visual regression:`, or ends in `: Visreg site pages`, plus any ticket whose machine block says `phase: visreg-site`. Keep the ones that change content on the visreg site. Storybook-only tickets (`phase: visreg`, Chromatic stories) belong to the developer and stay out of this phase.

For each ticket, read what it waits for (a feature ticket, an RC fix, a PR, or "the release") and check that it shipped, with Phase 7's Step 4 method. Hotfix releases count: a fix that shipped in a hotfix after the feature release unblocks its ticket too. Sort them into:

- **Ready:** what it waits for is on `master` and deployed
- **Still blocked:** it waits for a later release. Leave it in `Blocked`
- **Not blocked at all:** content repairs on `dev` that never waited for anything (a broken block, a dead embed). Fold them in

The router only promotes visreg-site tickets that are phase children with a feature parent. Standalone `Visreg:` tickets, raised from PR reviews and RC fixes, have no parent, so the router never moves them out of `Blocked`. This step is the only thing that does. Note any ready ticket whose machine block names the wrong phase, so it can be fixed.

### Step 2: Find what shipped with no visreg page

Walk the release's features and RC fixes from Phase 1. For each one that changes what a visitor sees, check whether a Step 1 ticket covers it or whether it already shows on an existing visreg page without any content change (a restyle of something already on a page needs no ticket, just a new baseline). List what is left as gaps. Admin-only changes (authoring forms, Layout Builder UI) are not visreg page work.

Offer each gap as a ticket through the `ticket` skill. Do not create them without approval.

### Step 3: Write the build plan

One markdown plan, per page: the path, new or edited, what it shows, which ticket(s) it closes, and the content it needs (nodes, terms, media). Order it:

1. Repairs to existing visreg content
2. Edits that add examples to existing pages
3. New block pages
4. Shared content under `/content-types`
5. Anything that needs new test posts, terms or events, since those also show up in every listing on the site

Also list what the build needs outside `dev`. A new `/blocks-for-visreg/<slug>` page gets no screenshot until `yalesites-org/yalesites-automated-tests` has a spec for that slug, and that is developer work: list the specs needed and who owns them, do not write them here. Flag any example that changes by date (a "Today" highlight, a calendar month), since it will diff on every run until it is masked or pinned.

Show the plan to the user and get approval. If it holds four or more calls, put them on a review board.

### Step 4: Build

Hand the approved plan to a build session, or build it here with the `yalesites-page-build` Layout Builder recipes, pointed at `dev` instead of yalesites.yale.edu. Before the first change, record the node count and the newest node ID on `dev`. After the last, confirm the only new nodes are the ones the plan named. Then check each page logged out: it returns `200`, shows every example the plan named, and is linked from the index.

### Step 5: Baselines and close-out

Run the `Visual regression (A/B)` workflow in `yalesites-automated-tests` with `dev` as the baseline and a current multidev as the comparison, and confirm the new examples appear in the captures. For each ticket, draft a comment with the page path and the section position of each example (most of these tickets ask for it), show the batch, and post and move the tickets to `Done` only after approval.

### Step 6: Report back

- Tickets built, with page paths
- Tickets still blocked, and the release each waits for
- Gaps found, and which became tickets
- Specs or masks owed in `yalesites-automated-tests`
- The `dev` node count before and after, and confirmation nothing else was left behind

Mark Phase 9 `done` in the state file with the built and still-blocked counts in the note.

---

## File Naming Conventions

| Deliverable | Filename |
|-------------|----------|
| Release notes | `release-notes-v[version]-draft.md` |
| Feature documentation | `feature-doc-[feature-name]-draft.md` |
| Email | `release-email-v[version]-draft.md` |
| Current Issues & Fixes | `current-issues-fixes-v[version]-draft.md` |

All draft files saved to the workspace folder.

---

## Notes

- Order by event, not by number: Phase 1 then Phase 5 at the RC cut; Phases 2, 3, 4 and 6 through the QA period; Phase 1 again right before the release; Phase 8 straddles both (verify and screenshots through the QA period, publish after the release ships); Phase 7 last
- Phase 1 runs twice. The pre-release refresh is what catches fixes made during QA
- Phase 9 runs last. Its tickets wait in `Blocked` for the release, and the router does not promote the standalone ones, so nothing else picks them up
- Phase 7 runs after the release is out, not with the rest — it needs the RC merged to `master` before it can verify anything
- Phase 8 straddles both events: its verify and screenshot steps run through the RC period, and its publish step waits for production to show the new version. It is the only phase where the agent publishes on yalesites.yale.edu (Phases 2 and 4 hand over drafts the team posts), and it never publishes without the user approving the batch
- If a release has no major new feature (e.g., a hotfix release), skip Phase 2
- The Current Issues & Fixes update (Phase 4) is not always needed every release — confirm before starting
- For collaboration releases, the partner name should appear in the release notes title, intro, and featured feature section — but doesn't need to be repeated in the email subject or docs page
- Tables don't render reliably in GitHub comments — always use bulleted lists for the PR reference section
- Issues live in `yalesites-org/YaleSites-Internal`; PRs live in `yalesites-org/yalesites-project` — don't mix them up when making API calls
- Phase 6 edits the skill's own reference files — this keeps the knowledge base self-maintaining across releases
- Phases 7 and 8 are the only phases that write to the YaleSites Board, and neither writes without explicit approval. Phase 7 writes ticket statuses; Phase 8 writes only its one publish ticket (create, tick, close). Board mechanics and field options live in the `ticket` skill's `references/board-status.md`
- The state file under `~/.claude/yalesites/release-prep/` is shared with the work dashboard's release prep board. Record decisions and phase completions there (see "Recording progress"); never clear a mark the dashboard wrote
- Broad backlog quality problems are out of Phase 7's scope and belong to the planned `backlog-hygiene` skill, which isn't released yet — Phase 7 only reconciles status against what shipped
