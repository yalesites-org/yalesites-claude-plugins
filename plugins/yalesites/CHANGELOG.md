# Changelog

## [1.0.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-v0.3.0...yalesites-v1.0.0) (2026-12-18)


### ⚠ BREAKING CHANGES

* **108:** yalesites-product is removed from the marketplace. Skill prefixes change, e.g. /yalesites-product:ticket is now /yalesites-ticket:ticket. Uninstall yalesites-product and install the plugins for your role.

### Features

* **108:** regroup plugins by who installs them ([#114](https://github.com/yalesites-org/yalesites-claude-plugins/issues/114)) ([2157554](https://github.com/yalesites-org/yalesites-claude-plugins/commit/2157554693e93a4768bbb8f64cf3d6b59433afba))
* add skill lint, CI script tests, and opt-in plugin evals ([#116](https://github.com/yalesites-org/yalesites-claude-plugins/issues/116)) ([9845daa](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9845daad95644951f6e965700cf588def41d6d27))


### Documentation

* **yalesites:** sync reference files with YaleSites v3.0.0 ([#123](https://github.com/yalesites-org/yalesites-claude-plugins/issues/123)) ([1a3427f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/1a3427f04fe2531d022a92a6ea445b036fe971b2))

## [0.3.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-v0.2.0...yalesites-v0.3.0) (2026-10-29)


### Features

* route ADRs to YaleSites-Internal instead of product repos ([12e65ea](https://github.com/yalesites-org/yalesites-claude-plugins/commit/12e65eadf1854cb7812ba68b706b0c9e3d575ad3))
* yalesites-portfolio skill from the 2026-10 live-site crawl, with consumer-skill pointers ([4bad4f5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/4bad4f5aa987d8601381ff24d14cb087e8a0db30))
* **yalesites-pr:** make the ADR check its own step and share the convention ([bd4329f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/bd4329f3ffb4afaac91da6c70fcb049734eb7fed))
* **yalesites:** final 2026-10 portfolio references with corrected feed classification ([869d99e](https://github.com/yalesites-org/yalesites-claude-plugins/commit/869d99ea912ca3a7d2e1bd330f6b0e8dc644817f))
* **yalesites:** portfolio skill references from the 2026-10 crawl, page-build and web-content pointers ([da22f5e](https://github.com/yalesites-org/yalesites-claude-plugins/commit/da22f5ee79c7d74ab6fece9c78eb52f8216b92cd))
* **yalesites:** scaffold yalesites-portfolio skill with core-skill pointer ([1db6f36](https://github.com/yalesites-org/yalesites-claude-plugins/commit/1db6f36ce83b34798f119b9df9ea948dae2f2c54))


### Bug Fixes

* **yalesites-portfolio:** add Top sites per block, note count bases, close review gaps ([735215f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/735215f11e30827744ecae51fc451fc61b03a5ca))
* **yalesites-portfolio:** reconcile counts, define position metrics, add block_counts ([d600ea5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d600ea58c7cffe97e1664085ab12d6404059f2a7))
* **yalesites-portfolio:** recount In-Line Message, caveat position stats, map Gallery variations ([ab5c5a8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ab5c5a80973208fcb8b3277423a564d7213247fb))
* **yalesites-portfolio:** stop citing selector-order position data as evidence ([b97107f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b97107f05f78597dffba153b655b929cba0ffcf6))
* **yalesites-pr:** make the ADR check safe to run unattended ([3ed2c3f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/3ed2c3f3b48f47998678643f91e6ac0e3c7c24eb))
* **yalesites-pr:** one ADR definition, safe companion checkouts, reruns ([550f59a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/550f59a91366777ee859f60777cf36411d89d450))


### Documentation

* **yalesites-portfolio:** size the nested-Text and ordering gap from a cached-markup sample ([24bf880](https://github.com/yalesites-org/yalesites-claude-plugins/commit/24bf880ceed76b06d3d96aca1f36b419c6aec27e))
