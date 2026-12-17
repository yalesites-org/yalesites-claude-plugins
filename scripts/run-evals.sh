#!/usr/bin/env bash
# Run plugin evals on demand. These make REAL model calls and use your Claude
# usage, so CI never runs them. Run them locally before opening a PR that
# changes a skill. See .github/CONTRIBUTING.md "Evals".
#
# Usage: scripts/run-evals.sh [--quick] [--plugin NAME]... [-- EXTRA claude plugin eval FLAGS]
#   --quick        trigger cases only, 1 run, no baseline arm (cheapest check)
#   --plugin NAME  limit to one plugin (repeatable); default: every plugin with evals/
#   EVAL_MAX_COST_USD  per-plugin spend ceiling (default 5)
set -uo pipefail
cd "$(dirname "$0")/.."

if ! command -v claude >/dev/null; then
  echo "claude CLI not found. Install Claude Code (2.1.269+) first." >&2
  exit 1
fi

plugins=()
flags=(--trust-plugin --no-publish --max-cost-usd "${EVAL_MAX_COST_USD:-5}" -j 4)
while [[ $# -gt 0 ]]; do
  case "$1" in
    --quick) flags+=(--tag trigger --runs 1 --ablation none); shift ;;
    --plugin) plugins+=("plugins/$2"); shift 2 ;;
    --) shift; flags+=("$@"); break ;;
    *) echo "Unknown option: $1 (pass claude flags after --)" >&2; exit 2 ;;
  esac
done

if [[ ${#plugins[@]} -eq 0 ]]; then
  for d in plugins/*/evals; do
    [[ -d "$d" ]] && plugins+=("$(dirname "$d")")
  done
fi
if [[ ${#plugins[@]} -eq 0 ]]; then
  echo "No plugin has an evals/ directory." >&2
  exit 1
fi

failed=0
for plugin in "${plugins[@]}"; do
  echo "=== $plugin ==="
  # The target must come before list-taking flags such as --tag.
  claude plugin eval "$plugin" "${flags[@]}" || failed=$((failed + 1))
done

echo ""
if [[ $failed -gt 0 ]]; then
  echo "Evals below threshold or errored in $failed plugin(s)."
  exit 1
fi
echo "All evals passed."
