# YaleSites Claude Plugins

A Claude Code plugin marketplace for the Yale ITS Digital Experiences team.

> **Important:** Review a plugin before installing. The YaleSites core team
> reviews all plugins in `/plugins/`. Plugins can include MCP servers, skills,
> and other executable components — only install plugins you trust.

## Available Plugins

| Plugin | Description | Install command |
|---|---|---|
| [yalesites](plugins/yalesites/) | Deep expertise on the YaleSites Drupal platform, plus the yalesites-portfolio skill: measured block adoption, config trends, exemplar sites and page patterns from a crawl of the live portfolio | `/plugin install yalesites@yalesites-claude-plugins` |
| [yalesites-product](plugins/yalesites-product/) | Release prep, ticket grooming, UX research, and source-site migration assessment for the product team | `/plugin install yalesites-product@yalesites-claude-plugins` |
| [yalesites-dev](plugins/yalesites-dev/) | Git, PR, and GitHub-issue workflow skills for developers | `/plugin install yalesites-dev@yalesites-claude-plugins` |
| [yalesites-security](plugins/yalesites-security/) | Security tooling — dependency supply-chain auditing (live OSV + GitHub malware advisories) | `/plugin install yalesites-security@yalesites-claude-plugins` |

New to Claude Code and the terminal? Install `yalesites-product`, then run `/yalesites-product:onboard` and Claude walks you through setup. A plain-language guide is in [plugins/yalesites-product/skills/onboard/README.md](plugins/yalesites-product/skills/onboard/README.md).

## Installation

### 1. Register this marketplace (once per machine)

Open Claude Code and run:

```
/plugin marketplace add yalesites-org/yalesites-claude-plugins
```

### 2. Browse available plugins

```
/plugin discover
```

### 3. Install a plugin

```
/plugin install yalesites@yalesites-claude-plugins
```

## Structure

- **`/plugins`** — Core team-maintained plugins, reviewed by
  `@yalesites-org/claude-core-team` before merge
- **`/external_plugins`** — Community plugins (not yet open for submissions)

## Testing

CI lints every skill and runs the skill script tests (no AI). Evals that call a real model
are opt-in: `scripts/run-evals.sh --quick`. See [.github/EVALS.md](.github/EVALS.md).

## Shared writing standards

`/standards` holds the canonical writing rules every skill that posts to GitHub follows:

| File | Governs |
|---|---|
| `github-communication-format.md` | Structure: what is visible, what collapses into `<details>`, what goes in the invisible `<!-- yalesites:agent -->` machine block |
| `github-writing.md` | Words: ASD-STE100 sentence rules, plain-language word swaps, and a visible-layer word budget per surface |
| `check-github-text.py` | Mechanical check of a draft against both |

Claude Code plugins cannot read each other's files, so each consuming plugin carries its
own copy under its host skill's `references/` and `scripts/`. **Those copies are
generated. Do not edit them.** Edit `/standards`, then:

```bash
bash scripts/sync-standards.sh
```

`scripts/validate-plugins.sh` (and therefore CI) fails if any copy has drifted.

## Posting screenshots

`gh` can't upload images to GitHub, so `yalesites-product` has a `github-screenshots` skill.
It commits the image to the `screenshots` branch of `yalesites-org/YaleSites-Internal` and prints
an `<img>` tag for the comment.

The image only shows for people with access to YaleSites-Internal (every org member). That makes
it work on YaleSites-Internal tickets, but not in public repos, including this one, so the script
refuses public targets. Details are in `plugins/yalesites-product/skills/github-screenshots/SKILL.md`.

## Contributing

See [CONTRIBUTING.md](.github/CONTRIBUTING.md) for the plugin contract,
versioning convention, and submission process.

## License

See individual plugin directories for license information.
