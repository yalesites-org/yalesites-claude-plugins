# Changelog

## [1.0.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-dev-v0.8.0...yalesites-dev-v1.0.0) (2026-12-18)


### ⚠ BREAKING CHANGES

* **108:** yalesites-product is removed from the marketplace. Skill prefixes change, e.g. /yalesites-product:ticket is now /yalesites-ticket:ticket. Uninstall yalesites-product and install the plugins for your role.

### Features

* **108:** regroup plugins by who installs them ([#114](https://github.com/yalesites-org/yalesites-claude-plugins/issues/114)) ([2157554](https://github.com/yalesites-org/yalesites-claude-plugins/commit/2157554693e93a4768bbb8f64cf3d6b59433afba))
* add skill lint, CI script tests, and opt-in plugin evals ([#116](https://github.com/yalesites-org/yalesites-claude-plugins/issues/116)) ([9845daa](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9845daad95644951f6e965700cf588def41d6d27))
* **phpunit-drupal:** run tests in ddev when YALESITES_LOCAL_DOCKER_TOOL=ddev ([#93](https://github.com/yalesites-org/yalesites-claude-plugins/issues/93)) ([67e3890](https://github.com/yalesites-org/yalesites-claude-plugins/commit/67e3890ae5e5051fd3664dd472ceaa1c77273bb1))
* **pr-feedback,yalesites-pr:** review multidev-only PRs like any other PR ([#137](https://github.com/yalesites-org/yalesites-claude-plugins/issues/137)) ([c94aa8f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c94aa8f52955715f9862cd4dbca4190c74c8df22)), closes [#135](https://github.com/yalesites-org/yalesites-claude-plugins/issues/135) [#136](https://github.com/yalesites-org/yalesites-claude-plugins/issues/136)
* **ticket:** split epics into feature epics and topic epics ([#130](https://github.com/yalesites-org/yalesites-claude-plugins/issues/130)) ([ef2d01b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ef2d01bbc1e4d41c49420192bb396b9110b42f73))
* **yalesites-pr:** close the ticket when a pr merges ([#129](https://github.com/yalesites-org/yalesites-claude-plugins/issues/129)) ([348dcca](https://github.com/yalesites-org/yalesites-claude-plugins/commit/348dccaba29037d66f272d2d07ad8d6fd3effed8))
* **yalesites-pr:** flag missing PR template headings in pr-body check ([c76aa14](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c76aa14fd886089b930721351071ee204e33dbc0))
* **yalesites-pr:** flag missing PR template headings in pr-body check ([af15aae](https://github.com/yalesites-org/yalesites-claude-plugins/commit/af15aaed25a69c1012328fd8b7eb5efab8fad188)), closes [#86](https://github.com/yalesites-org/yalesites-claude-plugins/issues/86)
* **yalesites-pr:** one testing step per acceptance criterion ([#120](https://github.com/yalesites-org/yalesites-claude-plugins/issues/120)) ([ab0b869](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ab0b8695d4e0473667528270671d42b82e6ccac7))
* **yalesites-pr:** require a multidev-only yalesites-project PR for companion PRs ([#109](https://github.com/yalesites-org/yalesites-claude-plugins/issues/109)) ([8ccf5ce](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8ccf5ce48190079f33f61959a5de042f8bd7225c))


### Bug Fixes

* **pr-feedback:** merge main into review-board calibration ([a0a2382](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a0a23824cc918efb720619f3767c9e96eade3549))
* **yalesites-pr:** cut multidev branch from the PR base ([#122](https://github.com/yalesites-org/yalesites-claude-plugins/issues/122)) ([57b9e07](https://github.com/yalesites-org/yalesites-claude-plugins/commit/57b9e07ab3f330c3d7aa702a9fffeff2ea795f0a))
* **yalesites-pr:** pass an explicit PR title and read it back ([#124](https://github.com/yalesites-org/yalesites-claude-plugins/issues/124)) ([698b26b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/698b26b464edd76e30b0598a9b26b6bc5831d5e5))

## [0.8.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-dev-v0.7.0...yalesites-dev-v0.8.0) (2026-10-29)


### Features

* **labels:** match the label cleanup and read Issue Types before sweep 2 ([105b333](https://github.com/yalesites-org/yalesites-claude-plugins/commit/105b33313ad7adcbd276f42af3585ab5c13cb0ff))
* **labels:** read Issue Types and the new workstream labels before sweep 2 ([536c95d](https://github.com/yalesites-org/yalesites-claude-plugins/commit/536c95d6bce4828a358bb6a0ff3e4783d0772c75))
* route ADRs to YaleSites-Internal instead of product repos ([12e65ea](https://github.com/yalesites-org/yalesites-claude-plugins/commit/12e65eadf1854cb7812ba68b706b0c9e3d575ad3))
* route ADRs to YaleSites-Internal instead of product repos ([a00d693](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a00d693422e89fd6cbb06e62bf1b48b94e1e772d))
* **router:** add the router routine and scope features as phased parent issues ([b1e79a8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b1e79a8c6ccd3f8f28a72698e069e0709daacaee))
* **ticket:** priority orders work inside a milestone, and every agent picks up in that order ([37c7b89](https://github.com/yalesites-org/yalesites-claude-plugins/commit/37c7b890538dd8f9e4d97c0d5ab2574f144eed7b))
* **ticket:** retire Size and set Risk when grooming ([6f661cc](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6f661ccc17454975e900dadb104c797e1efd5bc4))
* **ticket:** retire Size and set Risk when grooming ([44cd7df](https://github.com/yalesites-org/yalesites-claude-plugins/commit/44cd7dfe5caa56574eed12edb801135363acab02))
* **web-content:** add docs screenshot rules ([36150a9](https://github.com/yalesites-org/yalesites-claude-plugins/commit/36150a96f7d41a6cfbe5384fafd936f69b0ae790))
* **web-content:** third review round on the docs screenshot rules ([5dba6df](https://github.com/yalesites-org/yalesites-claude-plugins/commit/5dba6df52dac021b0e35be12a0b6918598d2e8f2))
* **yalesites-pr:** make the ADR check its own step and share the convention ([bd4329f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/bd4329f3ffb4afaac91da6c70fcb049734eb7fed))
* **yalesites-pr:** target the epic branch for epic work ([cb08da8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/cb08da8e49c09662d5ea5fdf156e81916fcba3b7))
* **yalesites-pr:** target the epic branch for epic work ([9b5b271](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9b5b2716b5140eba7ff58af96835730e8d90e88e))


### Bug Fixes

* **yalesites-pr:** allow only safe characters in a resolved epic branch name ([028b0f3](https://github.com/yalesites-org/yalesites-claude-plugins/commit/028b0f37e37178a4e1ce588849d60ad19bc4ecf4))
* **yalesites-pr:** define the ADR branch, track origin-only branches, push the ADR first ([d4e0aaf](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d4e0aaf4172defa3ea34f817b318bc4700f89b06))
* **yalesites-pr:** define the base once, move from the local branch, honor body-file ([df7534f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/df7534fa1dbb6d8151531e90e3aaa7ff603cdcbb))
* **yalesites-pr:** make the ADR check safe to run unattended ([3ed2c3f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/3ed2c3f3b48f47998678643f91e6ac0e3c7c24eb))
* **yalesites-pr:** move ADRs from the dev's branch without a second worktree ([f48c9dd](https://github.com/yalesites-org/yalesites-claude-plugins/commit/f48c9ddda22c01340b622092e73f3d1cbdbd2150))
* **yalesites-pr:** one ADR definition, safe companion checkouts, reruns ([550f59a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/550f59a91366777ee859f60777cf36411d89d450))
* **yalesites-pr:** renumber the ADR detection commands after the fetch moved out ([a61af2c](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a61af2c4c267eee6c19c4772e802e9201ab10149))
* **yalesites-pr:** reuse an epic's existing branch when it predates the naming convention ([50b8d41](https://github.com/yalesites-org/yalesites-claude-plugins/commit/50b8d41186209359f3759e5cfbb359fa83e274f0))


### Documentation

* **web-content:** second review round on the docs screenshot rules ([7ce3b86](https://github.com/yalesites-org/yalesites-claude-plugins/commit/7ce3b86123c8191e2fd68e5ad6fbcd0ffb431e36))

## [0.7.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-dev-v0.6.0...yalesites-dev-v0.7.0) (2026-09-29)


### Features

* **standards:** add a page-draft surface to check-github-text.py ([0cbeade](https://github.com/yalesites-org/yalesites-claude-plugins/commit/0cbeade18ac62c141a34242cf5a041d7c443dfd0))
* **yalesites-product:** add yalesites-web-content skill ([5145798](https://github.com/yalesites-org/yalesites-claude-plugins/commit/5145798a13db758a9744f4108efebeb3498e2bbd))


### Bug Fixes

* **standards:** match page-draft headings as whole lines ([6ffaf71](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6ffaf7198ef43fb01b0e0ef4d92e74017eb56baf))


### Refactoring

* **yalesites-product:** keep one copy of the shared STE rules ([7b3d341](https://github.com/yalesites-org/yalesites-claude-plugins/commit/7b3d341f65aaa9ab62f8a0a8d26c28b1f8813955))
