## Plugin checklist

- [ ] `plugin.json` has `name`, `version`, `description`, `author`, `keywords`
- [ ] `SKILL.md` has `name` and `description` in frontmatter
- [ ] `README.md` exists in the plugin root
- [ ] PR title is a Conventional Commit (`feat:`, `fix:`, `docs:`...) and `version` in `plugin.json` is untouched (release-please bumps it, see CONTRIBUTING.md)
- [ ] `bash scripts/validate-plugins.sh` passes locally
- [ ] `python3 scripts/lint_skills.py` and `bash scripts/run-skill-tests.sh` pass locally
- [ ] If a skill's behavior or `description` changed: ran `scripts/run-evals.sh --quick --plugin <name>` (optional, uses Claude usage; see `.github/EVALS.md`)
- [ ] Tested by installing locally: `/plugin install <name>@yalesites-claude-plugins`

## What changed

<!-- Brief description of what this PR adds or updates -->

## Why

<!-- What problem does this solve or what need does it address? -->
