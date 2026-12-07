# Testing plugins: checks and evals

Two layers. Only the first runs in CI.

| Layer | What it checks | Uses AI? | Runs |
|---|---|---|---|
| **Checks** | Skill frontmatter, broken links, script tests | No | Every PR (CI) and locally |
| **Evals** | Does the right skill fire, and does it change the answer? | Yes, real usage | **On demand, locally** |

## Checks (free, automatic)

```bash
python3 scripts/lint_skills.py       # lint every SKILL.md (needs: pip install pyyaml)
bash scripts/run-skill-tests.sh      # run every test_*.py next to a skill script
bash scripts/validate-plugins.sh     # plugin structure
```

`lint_skills.py` fails on unparseable frontmatter, a missing `name`/`description`, a bad
`name` format, and links or `${CLAUDE_SKILL_DIR}/...` paths that point at a missing file.
It only warns (CI stays green) about a name that differs from its directory, a
description over 1,536 characters (the skill listing truncates it), a `SKILL.md` over
500 lines, and unreferenced `references/` files. Use `--strict` to fail on warnings.

Quote any frontmatter value that contains `: ` or starts with `[`. Plain YAML cannot
parse it.

If a skill ships a script, ship a `test_*.py` beside it. `run-skill-tests.sh` finds it
and fails if it collects zero tests.

## Evals (opt-in, uses your Claude usage)

Evals use Claude Code's built-in `claude plugin eval` (2.1.269 or later). Each case runs a
real prompt in an isolated session with only that plugin loaded, then scores the result.
Every case runs twice: once **with** the plugin and once **without**. The difference (Δ)
is what the plugin adds. A skill that scores the same without the plugin is not earning
its context cost.

**We do not gate PRs on evals.** Run them yourself before opening a PR that changes a skill:

```bash
scripts/run-evals.sh --quick --plugin yalesites-dev   # trigger cases only, 1 run, no baseline: cents
scripts/run-evals.sh --plugin yalesites-dev           # full suite for one plugin
scripts/run-evals.sh                                  # every plugin with an evals/ dir
EVAL_MAX_COST_USD=2 scripts/run-evals.sh              # tighter spend ceiling (default 5 per plugin)
scripts/run-evals.sh --plugin yalesites-dev -- --case 'behavior-*' --runs 1   # pass claude flags after --
```

Reports land in `plugins/<plugin>/evals/results/` (gitignored). Open `report.html`.

**When to run which.** Changed a skill's `description`: `--quick`. Changed a skill's body or
references: the plugin's full suite. Added a skill: add a case (see below).

## Layout

```
plugins/<plugin>/evals/
  <kind>-<what>/
    prompt.md          # frontmatter + the user prompt
    graders/
      <name>.md        # one grader per file; frontmatter sets the type
```

Case names start with a kind: `trigger-<skill>`, `negative-<what>`, `behavior-<what>`.
Tag each case the same way (`tags: [trigger]`, `[trigger, negative]`, `[behavior]`);
`--quick` selects `trigger`.

## Patterns we use

### 1. Trigger case: the skill fires

Use a realistic prompt a user would actually type, not the skill's own description.

```markdown
---
tags: [trigger]
runs: 3
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---
Look up issue 1234 in YaleSites-Internal so I can understand what it is asking for.
```

`graders/skill-fired.md` (replace the skill name; the optional prefix handles plugin namespacing):

```markdown
---
type: tool_used
tool: Skill
input_match: '"skill"\s*:\s*"(?:[\w-]+:)?issue-lookup"'
---
```

Free to grade (no judge model). With the baseline arm on, this grader is shown as an
indicator and not scored, because it can never pass without the plugin.

### 2. Near-miss negative: a similar prompt must NOT fire the skill

A negative that is obviously unrelated ("what is the capital of France?") proves nothing.
Pick a prompt in the skill's neighborhood that it should leave alone, and a sibling skill
that should win instead (`issue-lookup` vs `issue-plan`, `ticket` vs `ticket-sync`).

```markdown
---
type: tool_used
tool: Skill
min: 0
max: 0
arm: both
---
```

### 3. Behavior case: the skill changes the answer

Use it when a skill carries facts or rules the model would not otherwise know. Pin the
prompt to a fact only the skill contains, then grade the outcome:

- Prefer **`regex`** graders for exact tokens (a function name, a URL path). Free and stable.
- Use **`llm`** graders for judgment ("does not recommend X"). Write a PASS and a FAIL
  condition in the rubric. A regex that bans a word fails when the answer mentions it
  while warning against it. That is how our first hook-naming grader broke.
- Add a `skill-fired.md` grader as an indicator.

Example: `plugins/yalesites-dev/evals/behavior-drupal-hook-naming`. Our core is Drupal 10 with
no `#[Hook]` attribute. With the skill, answers use procedural `ys_core_form_alter`; without
it, the model often reaches for `#[Hook]`. That Δ is the proof the skill works.

**Check the baseline.** After writing a behavior case, read the `W/OUT` column. If the
no-plugin arm already scores 1.0, the case does not test the skill. Make the prompt rely on
a fact that is in the skill and not general knowledge.

## Writing good cases

- Use `runs: 3`. Triggering is probabilistic, and one run is noise.
- Keep prompts realistic and short. Vary phrasing across cases for the same skill.
- Keep `max_turns` roomy (6 to 8): a skill that loads references uses turns.
- Prefer deterministic graders (`regex`, `tool_used`) over `llm`; judges cost usage and drift.
- Grade the outcome, not the exact wording.
- Do not grant `Bash`, `Write` or `Edit` unless the case needs it. Evals run in a throwaway
  workspace, but keep the surface small.
- A failing case is a signal: fix the skill (usually its `description`), not the grader,
  unless the grader is plainly wrong.

## Adding evals to a new skill

Not required to merge, but recommended. Minimum useful set: **one trigger case, one
near-miss negative**. Add a behavior case when the skill holds facts or rules the model
would not know. Copy a case from `plugins/yalesites-dev/evals/`, rename it, change the
prompt and skill name, then run `scripts/run-evals.sh --plugin <plugin> -- --case '<name>*'`.

Full grader reference: https://code.claude.com/docs/en/plugin-evals
