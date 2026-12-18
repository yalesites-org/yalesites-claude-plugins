#!/usr/bin/env bash
# Print the base branch for a YaleSites issue: the epic integration branch if the
# issue sits under an epic, else the repo default branch (also for the epic issue
# itself, whose own PR targets the default branch).
# The epic is the nearest of the issue, its parent, grandparent or great-grandparent
# with Issue Type Epic in YaleSites-Internal (or the retired "epic" label, still honored),
# or a feature epic (Issue Type Feature, title "Feature: ...") two or more levels up: a
# Dev piece sits under the feature's Dev stage, which sits under the feature epic. A stage
# ticket itself (a direct child of the feature epic) still targets the default branch.
# A declared "Base branch: `develop`" (or main/master) means the epic ships its pieces on
# their own: every issue under it targets the default branch and nothing is created.
# The draft integration PR for a feature epic always says "References", never "Closes":
# merging the Dev stage's integration PR must not close the feature epic while its QA,
# Docs and Visreg stages are still open.
# Usage: epic-branch.sh <issue-number> <repo> [--ensure]
#   --ensure creates the epic branch (empty commit) and its draft Epic PR if missing.
# The branch name is the first hit of: a "Base branch: `name`" line in the epic body,
# an open Epic-labelled PR titled "<epic>: ..." (any repo), an existing <epic>-* branch
# (any repo), else a generated <epic>-<slug>.
# stdout is only the branch name. Diagnostics go to stderr. Works on bash 3.2.
set -euo pipefail

issue=${1:?usage: epic-branch.sh <issue> <repo> [--ensure]}
repo=${2:?usage: epic-branch.sh <issue> <repo> [--ensure]}
ensure=${3:-}
org=yalesites-org
repos=(yalesites-project atomic component-library-twig tokens)
default=develop
[[ $repo == tokens ]] && default=main
[[ " ${repos[*]} " == *" $repo "* ]] || { echo "unknown repo: $repo" >&2; exit 2; }

# shellcheck disable=SC2016  # $n is a GraphQL variable
q='fragment F on Issue{number title body issueType{name} labels(first:20){nodes{name}}}
query($n:Int!){repository(owner:"yalesites-org",name:"YaleSites-Internal"){issue(number:$n){...F parent{...F parent{...F parent{...F}}}}}}'
info=$(gh api graphql -f query="$q" -F n="$issue" --jq '.data.repository.issue') \
  || { echo "cannot read issue $issue" >&2; exit 1; }
# Nearest epic: .key is how many levels above the issue it sits.
pick='[., .parent, .parent.parent, .parent.parent.parent] | to_entries
  | map(select(.value != null and (.value.issueType.name == "Epic" or any(.value.labels.nodes[]; .name=="epic")
      or (.key >= 2 and .value.issueType.name == "Feature" and (.value.title | test("^\\s*feature\\s*:"; "i"))))))
  | first | .value'
epic=$(jq -r "$pick"' | if . == null then "" else "\(.number)\t\(.issueType.name // "-")\t\(.title)" end' <<<"$info")
if [[ -z $epic ]]; then echo "$default"; exit 0; fi
IFS=$'\t' read -r num etype title <<<"$epic"
# The epic issue itself targets the default branch.
if [[ $num == "$issue" ]]; then echo "$default"; exit 0; fi
title=$(sed -E 's/^[[:space:]]*([Ee][Pp][Ii][Cc]|[Ff][Ee][Aa][Tt][Uu][Rr][Ee])[[:space:]]*:[[:space:]]*//' <<<"$title")

# Declared base branch in the epic body: > **Base branch:** `name`.
# shellcheck disable=SC2016  # backticks are literal in the sed pattern
declared=$(jq -r "$pick"' | .body // ""' <<<"$info" \
  | sed -nE 's/.*Base branch:[^`]*`([^`]+)`.*/\1/p' | head -1)
# An epic whose pieces ship on their own declares the default branch: no epic branch.
if [[ $declared =~ ^(develop|main|master)$ ]]; then echo "$default"; exit 0; fi

# Prints the head branch of the open Epic PR titled "<epic>:" in repo $1 (empty if none);
# fails on API error or 2+ matches.
find_pr_branch() {
  local m
  m=$(gh pr list -R "$org/$1" --label Epic --state open --limit 100 --json title,headRefName \
    --jq ".[] | select(.title | startswith(\"$num:\")) | .headRefName") \
    || { echo "API error listing Epic PRs in $1" >&2; return 1; }
  if [[ $m == *$'\n'* ]]; then echo "several Epic PRs for $num in $1: ${m//$'\n'/ }" >&2; return 1; fi
  printf '%s' "$m"
}

# Prints the one branch named <epic>-* in repo $1 (empty if none); fails on API error or 2+ matches.
find_branch() {
  local refs m
  refs=$(gh api "repos/$org/$1/git/matching-refs/heads/$num-" --jq '.[].ref') \
    || { echo "API error listing branches in $1" >&2; return 1; }
  m=$(grep "^refs/heads/$num-" <<<"$refs" || true)
  m=${m//refs\/heads\//}
  if [[ $m == *$'\n'* ]]; then echo "several $num-* branches in $1: ${m//$'\n'/ }" >&2; return 1; fi
  printf '%s' "$m"
}

# Reuse any existing name: target repo first, then yalesites-project, then the rest.
order=("$repo")
[[ $repo != yalesites-project ]] && order+=(yalesites-project)
for r in "${repos[@]}"; do [[ $r != "$repo" && $r != yalesites-project ]] && order+=("$r"); done
branch=$declared
if [[ -z $branch ]]; then
  for r in "${order[@]}"; do
    b=$(find_pr_branch "$r") || exit 1
    if [[ -n $b && -n $branch && $b != "$branch" ]]; then
      echo "Epic PRs for $num disagree on branch: $branch vs $b" >&2; exit 1
    fi
    [[ -n $b ]] && branch=$b
  done
fi
if [[ -z $branch ]]; then
  for r in "${order[@]}"; do
    branch=$(find_branch "$r") || exit 1
    [[ -n $branch ]] && break
  done
fi
if [[ -z $branch ]]; then
  slug=$(printf '%s' "$title" | tr '[:upper:]' '[:lower:]' | tr -cs 'a-z0-9' '-' | sed -E 's/^-+|-+$//g')
  slug=$(printf '%s' "$slug" | cut -c1-"$((40 - ${#num} - 1))" | sed -E 's/-+$//')
  branch="$num-$slug"
fi

# Names come from editable text (epic body, PR heads, branches): allow only safe characters.
if [[ ! $branch =~ ^[A-Za-z0-9._/-]+$ || $branch == -* || $branch =~ ^(develop|main|master)$ ]] \
  || ! git check-ref-format --branch "$branch" >/dev/null 2>&1; then
  echo "invalid base branch for epic $num: $branch" >&2; exit 1
fi

if [[ $ensure == --ensure ]]; then
  api=repos/$org/$repo
  refs=$(gh api "$api/git/matching-refs/heads/$branch" --jq '.[].ref') \
    || { echo "API error checking $branch in $repo" >&2; exit 1; }
  if ! grep -qxF "refs/heads/$branch" <<<"$refs"; then
    echo "creating $branch in $repo" >&2
    read -r head tree < <(gh api "$api/commits/$default" --jq '.sha+" "+.commit.tree.sha')
    new=$(gh api "$api/git/commits" -f message="chore($num): start epic branch

Created with AI" -f tree="$tree" -f "parents[]=$head" --jq .sha)
    gh api "$api/git/refs" -f ref="refs/heads/$branch" -f sha="$new" --jq .ref >&2
  fi
  open=$(gh pr list -R "$org/$repo" --head "$branch" --state open --json number --jq length)
  if [[ $open == 0 ]]; then
    echo "opening draft PR for $branch in $repo" >&2
    # Keyword for a topic epic. A feature epic always gets References, whatever this
    # says, so its Dev integration PR never closes it early (see header).
    link_kw=References
    if [[ $etype == Feature ]]; then link_kw=References; fi
    label=()
    if out=$(gh api "$api/labels/Epic" 2>&1); then
      label=(--label Epic)
    elif [[ $out == *"Not Found"* || $out == *404* ]]; then
      echo "warning: no Epic label in $repo" >&2
    else
      echo "$out" >&2; exit 1
    fi
    gh pr create -R "$org/$repo" --draft --assignee @me ${label[@]+"${label[@]}"} --base "$default" --head "$branch" \
      --title "$num: $title" \
      --body "Integration branch for epic $org/YaleSites-Internal#$num. Sub-issue PRs target this branch.

$link_kw $org/YaleSites-Internal#$num

Created with AI" >&2
  fi
fi
echo "$branch"
