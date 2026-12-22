---
name: pr-brief
description: "Write the local pre-review brief for one YaleSites PR: read the diff and linked issue, find the feature's design handoff, map the acceptance criteria, list mechanical findings, the regression surface, where to test, a draft test plan, and the product calls held for a human. Writes one markdown file and nothing else. Never posts to GitHub, comments, or changes labels or assignees. Used by pr-feedback when no current brief exists; also runnable on its own, e.g. 'brief PR 1560', 'write a pre-review brief for clt 728'."
argument-hint: "<repo>#<number> [--dry-run is accepted and ignored: this skill never posts]"
---

# PR brief

Writes the brief `pr-feedback` starts from, so the human review is judgment, not homework. The
file format is the contract in `../pr-feedback/references/brief-format.md`. Read it first and
follow it exactly.

**This skill is read-only on GitHub.** No comment, no review, no label, no assignee, no edit to a
PR or issue. Its only output is one local file. `--dry-run` is accepted so callers can pass it,
and changes nothing.

**Repos:** `yalesites-project`, `component-library-twig`, `atomic`, `tokens`, `yale-ui-cl`.
Issues live in `yalesites-org/YaleSites-Internal`, except a `yale-ui-cl` PR's issue, which lives
in `yalesites-org/yale-ui-cl`. If the repo is not clear, ask. Do not guess.

## Step 1: Read the PR, its siblings, and the issue

```bash
gh pr view NUMBER --repo yalesites-org/REPO \
  --json title,body,author,assignees,labels,headRefOid,files,url
gh pr diff NUMBER --repo yalesites-org/REPO
gh pr checks NUMBER --repo yalesites-org/REPO
```

- Read the whole diff, not just the file list.
- Find the linked issue in the PR body (usually `## [#NNNN :: Title](url)`) and read it from
  the issue repo for this PR: `yalesites-org/yale-ui-cl` when the PR is in `yale-ui-cl`,
  `yalesites-org/YaleSites-Internal` for every other repo. If the link in the PR body names a
  repo, use that one.

  ```bash
  ISSUE_REPO=YaleSites-Internal   # yale-ui-cl when REPO is yale-ui-cl
  gh issue view NNNN --repo "yalesites-org/$ISSUE_REPO" --json title,body,labels
  ```

  No linked issue is itself worth noting under **Your calls**.
- **Siblings:** open PRs in the other repos whose title carries the same ticket number. Read
  their diffs too. Acceptance criteria are often split across repos.
- For `yale-ui-cl`, also read the PR's existing review threads, so the brief does not repeat
  what is already open there.

## Step 1b: Find the design handoff

A Development ticket is one phase of a feature: a parent issue with one sub-issue per phase
(UX, Design, Development, QA, Docs, Visual regression), and a big Development phase can have
one-repo pieces under it. The mockups the PR should match sit on the feature's **Design** (and
**UX**) phase, which the dev ticket often does not link. Look them up whether or not it does:

```bash
python3 <skill-dir>/../pr-feedback/scripts/design-handoff/find_handoff.py REPO#NUMBER --markdown
```

It walks up from the PR's ticket (native sub-issue parent first, then the `parent:` line in the
ticket's `<!-- yalesites:agent -->` block) to the first ticket with a Design or UX phase child
(`phase: design` or `phase: ux` in that child's machine block, or a `<Feature>: Design` /
`Design: ...` title), and reads each one: the spec's TL;DR, the latest handoff comment, and every
mockup image, attached file, and design link. Run it without `--markdown` for the same result as
JSON.

| It says | Write under **Design handoff** |
|---|---|
| `found` | Its output, then replace the last line with what the handoff covers in this PR: which mockups or spec lines match the components, layouts, or states this diff touches, and which parts belong to a sibling PR or a later piece |
| `none` | Its one line (`No design handoff found: ...`). No parent, or no Design phase, is a normal state. Never invent a handoff or go looking for mockups anywhere else |
| `error` (exit 3) | `Lookup failed:` and the reason, and the same line under **Not checked here**. Never write "no design handoff found" when the lookup could not run |

When the handoff is found, **read it** before Step 2: the spec, the handoff comment, and the
mockups (open the images; an HTML mockup in a zip is read as text here, and pr-feedback
screenshots it). The mockups are a second source of truth beside the acceptance criteria.

## Step 2: Work through the diff

- **AC coverage.** For each acceptance criterion: covered here (`file:line`), covered in a
  sibling (`repo#number`), or not covered anywhere.
- **Regression surface.** For each shared thing the diff touches (a component, an SCSS partial,
  a form alter, a service, a config default), grep for every other consumer and name each one.
- **Edge cases.** Empty states, role gating, accessibility (labels, headings, `scope`, focus,
  alt text), small screens, long content.
- **CI claims.** Before saying a check covers something, read its workflow file's triggers and
  path filters.
- **Answer your own questions first.** Check the diff, the repo, the issue thread, and sibling
  PRs. Record each as answered (with what you checked) or held for a human.
- **Against the design handoff.** For each mockup or spec line that covers this diff, check
  the diff against it: layouts and variants offered, order and placement, labels and copy, which
  states exist (empty, collapsed, phone width), theme and color choices. Note each difference in
  one line with the mockup it comes from. You cannot see the built result here, so a difference
  you can only suspect from code is still worth a line; say it is suspected.
- **`yale-ui-cl` only:** build the Parity map against the matching Twig Storybook story and the
  YaleSites option set (`ys_themes.component_overrides.yml` in `yalesites-project`). Sort each
  difference into one of the four kinds in `brief-format.md`.

## Step 3: Sort what you found

| Kind | Goes under |
|---|---|
| Mechanical: exact file and line, a concrete wrong behavior, no guess about intent | **Acceptance criteria coverage** (as not covered) or **Your calls**, stated as a finding with `file:line` |
| A question you answered yourself | **Already answered, no action needed** |
| Copy, defaults, role gating, scope, UX, or anything you are unsure of | **Your calls**, as a question |
| A difference between the PR and the design handoff | **Your calls**, as a design question starting `Design handoff:`, naming the mockup (file or link) and what differs. Never a finding: only a human rules on design, and the mockup may be the thing that changed |
| Missing visreg test content, or a docs item the AC asks for | **Follow-ups worth a ticket** |

Never send a finding to the developer. That is the reviewer's call, made in `pr-feedback`.

## Step 4: Where to test and the draft plan

Resolve the environment by probing, per `../pr-feedback/references/preview-environments.md`. A
URL that does not answer is worse than "no environment". Then draft the test plan: AC first, one
step per regression consumer, then the rows from `../pr-feedback/references/beyond-ac-checks.md`
whose trigger matches the diff. When a design handoff was found, add one step per mockup that
covers this PR: "compare against the handoff", naming the mockup and the page, story, or state
that shows the same thing. Mark each step AC, regression, handoff, or row N, and name any step
that needs a role other than platform admin. Keep it a draft.

## Step 5: Write the file

Write to `<brief_dir>/<repo>-<number>.md`. `brief_dir` comes from
`~/.claude/yalesites/pr-feedback/config.json`, default `~/.claude/yalesites/pr-feedback/briefs`.
Create the folder if needed. Overwrite any older brief for the PR. Use the header and section
order from `brief-format.md`, with **Written by:** `pr-brief` and **Audit outcome:** `local brief
only, nothing posted`. Write `None.` under an empty section.

Write as an observer ("the template does not guard..."), not as the reviewer. No em dashes.

## Step 6: Report

One short paragraph: the file path, the SHA, how many AC items are not covered, how many calls
are held, the design handoff (its ticket, or "none found"), and the environment URL. When `pr-feedback` called this skill, return to it.
