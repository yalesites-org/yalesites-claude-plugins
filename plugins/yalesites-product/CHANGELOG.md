# Changelog

## [0.18.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.17.0...yalesites-product-v0.18.0) (2026-12-08)


### Features

* add skill lint, CI script tests, and opt-in plugin evals ([#116](https://github.com/yalesites-org/yalesites-claude-plugins/issues/116)) ([9845daa](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9845daad95644951f6e965700cf588def41d6d27))
* **design-pass:** add a first design pass skill, and ask for block regions in the ticket skill ([#99](https://github.com/yalesites-org/yalesites-claude-plugins/issues/99)) ([61f42fc](https://github.com/yalesites-org/yalesites-claude-plugins/commit/61f42fc8e6aeac427860ec36dd044de5d4e2a43f))
* **design-pass:** add block picker icon and section color contrast check ([9ae35a3](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9ae35a3cc832ee7522414672597f51ec60fc26c9))
* **design-pass:** add block picker icon and section color contrast check ([c4eff52](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c4eff52aec48bcdf7ee5a791706d0f7948e791d0))
* **feature-planning:** add a planning session that ends in a decision record ([#89](https://github.com/yalesites-org/yalesites-claude-plugins/issues/89)) ([1c4b68b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/1c4b68b574afc3a0c9704914bfdc7704a8a31f2e))
* **page-build:** reuse a saved cas login between builds ([#96](https://github.com/yalesites-org/yalesites-claude-plugins/issues/96)) ([4554ab5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/4554ab53406de055e57f026440990fe402592c4a))
* **pr-feedback:** add an ELI5 check for review board packets ([#104](https://github.com/yalesites-org/yalesites-claude-plugins/issues/104)) ([cd1d61b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/cd1d61b4c554693537e92702bdb986412f158901))
* **pr-feedback:** drive yale-ui-cl PRs on their Storybook ([#85](https://github.com/yalesites-org/yalesites-claude-plugins/issues/85)) ([d6f3de4](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d6f3de4e2ad9ac25e736a4399bd361f80574faae))
* **pr-feedback:** plain-words gist, titles, no auto-advance, optional rulings ([#97](https://github.com/yalesites-org/yalesites-claude-plugins/issues/97)) ([6429552](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6429552f858fa146542e2412a58c5e1420283191))
* **pr-feedback:** require a picture on every visual review board question ([#110](https://github.com/yalesites-org/yalesites-claude-plugins/issues/110)) ([d7403c1](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d7403c1d39e73f891cc6eb91c8dd6d46d444d5f5))
* **pr-feedback:** seal guesses and show blind questions on the review board ([260f368](https://github.com/yalesites-org/yalesites-claude-plugins/commit/260f368dbc40b5432cb8790911c3e815bffe1068))
* **pr-feedback:** seal guesses and show blind questions on the review board ([41dde03](https://github.com/yalesites-org/yalesites-claude-plugins/commit/41dde033a033ebd8e6822b157692b5cc78473498))
* **pr-feedback:** use review board answers a reviewer already gave in a dashboard ([#105](https://github.com/yalesites-org/yalesites-claude-plugins/issues/105)) ([9a6d1bf](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9a6d1bfbabcc85252e249c08e99d66171f765b04))
* **rc-domino-hunt:** allow read and write testing on a reserved hunt site ([#91](https://github.com/yalesites-org/yalesites-claude-plugins/issues/91)) ([49ef73f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/49ef73fbcc28916b7c3410a2ad32ec69b8a795c1))
* **router:** flag developers under their To Do floor and gate new embed providers ([#90](https://github.com/yalesites-org/yalesites-claude-plugins/issues/90)) ([65d4458](https://github.com/yalesites-org/yalesites-claude-plugins/commit/65d44580ee54039a0bc4aebce0678483131ddc7c))
* **ticket,router:** make visreg site pages wait for the release ([#106](https://github.com/yalesites-org/yalesites-claude-plugins/issues/106)) ([c672aa2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c672aa27f5692bb50ac47dfd435f4fc16b24646b))
* **yalesites-page-build:** place approved screenshots on staged drafts ([#94](https://github.com/yalesites-org/yalesites-claude-plugins/issues/94)) ([40d6162](https://github.com/yalesites-org/yalesites-claude-plugins/commit/40d61623fe9720e1c8d9c4c3b6021c1349a19c9b))
* **yalesites-pr:** flag missing PR template headings in pr-body check ([c76aa14](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c76aa14fd886089b930721351071ee204e33dbc0))
* **yalesites-pr:** flag missing PR template headings in pr-body check ([af15aae](https://github.com/yalesites-org/yalesites-claude-plugins/commit/af15aaed25a69c1012328fd8b7eb5efab8fad188)), closes [#86](https://github.com/yalesites-org/yalesites-claude-plugins/issues/86)
* **yalesites-product:** catch tickets left stale when a ticket they depend on closes ([#88](https://github.com/yalesites-org/yalesites-claude-plugins/issues/88)) ([97bdc37](https://github.com/yalesites-org/yalesites-claude-plugins/commit/97bdc375248b17905db3dc0f5d20b2ae59054733))


### Bug Fixes

* **design-pass:** point block picker wiring at the profile's config/sync ([a11df3d](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a11df3d48ef7a4c36cc85a8f5ed6a08d4de199c5))
* **pr-feedback:** group batch questions whose pr is a bare ref string ([#95](https://github.com/yalesites-org/yalesites-claude-plugins/issues/95)) ([210f2b4](https://github.com/yalesites-org/yalesites-claude-plugins/commit/210f2b47d49b5f51b59afe730b0f201ed3f1d9a6))
* **pr-feedback:** keep "not recommended" intact when hiding our pick ([6ca649f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6ca649fb3ce0717c3e479c5e4068f07440343342))
* **pr-feedback:** let a recommended option win over a guess when sealing ([a0764d2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a0764d2c206509882ea5f36bbdda04c95741345e))
* **pr-feedback:** merge main into review-board calibration ([a0a2382](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a0a23824cc918efb720619f3767c9e96eade3549))
* **pr-feedback:** never pre-fill a hidden guess; blind follows the seal ([c626122](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c62612297804f701e6eaff57c6c5a33922d197b6))
* **pr-feedback:** redraw the reveal after every pick ([5275ddb](https://github.com/yalesites-org/yalesites-claude-plugins/commit/5275ddb8e72003a2e0958612a5b9b0245faba478))
* **pr-feedback:** seal with the packet-level pr when a question has none ([8a0af4c](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8a0af4c8950583cdaff8d73c6245ded2316848da))
* **skills:** give one all-scopes gh auth fix instead of plain login ([#103](https://github.com/yalesites-org/yalesites-claude-plugins/issues/103)) ([85c5ac5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/85c5ac5ef6bad8447cf3cd19f4dc161b60359f87))

## [0.17.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.16.0...yalesites-product-v0.17.0) (2026-10-29)


### Features

* **onboard:** add a setup skill so non-technical teammates can run /ticket ([421ebec](https://github.com/yalesites-org/yalesites-claude-plugins/commit/421ebec911fc682c6be35b6bc3029a8505ba6db1))
* **onboard:** continue on a Mac with no admin and no command line tools ([c58a11a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c58a11a940f87b1b8d82e03ad681681d64672eee))

## [0.16.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.15.0...yalesites-product-v0.16.0) (2026-10-29)


### Features

* **docs-board:** move docs tickets to done once the draft is staged ([ae886e8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ae886e834aebb559ff7b34bab4098663ab92d1b6))
* **docs-board:** move docs tickets to done once the draft is staged ([0ee37c6](https://github.com/yalesites-org/yalesites-claude-plugins/commit/0ee37c6ca4b34c7a92c3c3e08c8975abe885ab3e))
* **labels:** match the label cleanup and read Issue Types before sweep 2 ([105b333](https://github.com/yalesites-org/yalesites-claude-plugins/commit/105b33313ad7adcbd276f42af3585ab5c13cb0ff))
* **labels:** read Issue Types and the new workstream labels before sweep 2 ([536c95d](https://github.com/yalesites-org/yalesites-claude-plugins/commit/536c95d6bce4828a358bb6a0ff3e4783d0772c75))
* **pr-feedback:** add an About panel to the review board ([1307180](https://github.com/yalesites-org/yalesites-claude-plugins/commit/1307180096e37d805d34db3a9ab0206fe43006e1))
* **pr-feedback:** add an About panel to the review board ([18d3bd5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/18d3bd5ffdb5308dd7055f9877cfe84d72f9b573))
* **pr-feedback:** bring yale-ui-cl into scope everywhere ([649693d](https://github.com/yalesites-org/yalesites-claude-plugins/commit/649693d36c423871c1f1cca05ac2b39289946126))
* **pr-feedback:** hold ready to merge on yale-ui-cl until the second approval ([9b9b522](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9b9b522e0e6ca714327ed80e098cfde354c3ad95))
* **pr-feedback:** hold ready to merge on yale-ui-cl until the second approval ([73b7774](https://github.com/yalesites-org/yalesites-claude-plugins/commit/73b7774a7ee685483a0e3bc0c48222333eb2c1f9))
* **pr-feedback:** link each side of a review-board comparison and keep test content on PR multidevs ([0da1fa7](https://github.com/yalesites-org/yalesites-claude-plugins/commit/0da1fa79b00173a7cfa95d36008572106a099bf6))
* **pr-feedback:** link each side of a review-board comparison and keep test content on PR multidevs ([ff9a1a9](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ff9a1a9a494ff1c5b9a6b0e57d16d13286acdd1d))
* **pr-feedback:** put open review calls on the record as needs-decision or follow-up ([b0b36d0](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b0b36d043c61dbc331bf89eccbd137c38272b1fd))
* **pr-feedback:** restore the unattended prep mode lost in a stacked merge ([b2fb42a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b2fb42a38ec9f8aaabf022e24085f86751bfae6f))
* **pr-feedback:** restore the unattended prep mode lost in a stacked merge ([e7e57a5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/e7e57a5d3240d8d053a52e976ec6122454910c75))
* **pr-feedback:** review board v2, and finishing the board finishes the review ([f688e6b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/f688e6b473dec52d73b89e590ca6ec6eaf7b6dc6))
* **pr-feedback:** review board v2, and finishing the board finishes the review ([311ba61](https://github.com/yalesites-org/yalesites-claude-plugins/commit/311ba612498e515b1560bd4203fd0dbe5df7c827))
* **rc-domino-hunt:** add a skill that hunts the RC for what PR testing missed ([12f5d31](https://github.com/yalesites-org/yalesites-claude-plugins/commit/12f5d318a227b6887ea058c27ce009fdbb011d0f))
* **rc-domino-hunt:** hunt the RC for bugs PR testing missed ([393099f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/393099f9af20f47d07e0a3b97951d88c9be650b6))
* **rc-domino-hunt:** run phone checks in mobile WebKit, not narrow Chrome ([f4549b1](https://github.com/yalesites-org/yalesites-claude-plugins/commit/f4549b1f86784bc0a009122be5a5dd8d81756aa5))
* **release-prep:** finish and publish the staged docs drafts in a Phase 8 ([b05efd2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b05efd2e40b5865107bd1b67ae8226750dfcbc76))
* **release-prep:** finish and publish the staged docs drafts in a Phase 8 ([57b3509](https://github.com/yalesites-org/yalesites-claude-plugins/commit/57b35095570f544d0e161de31c4ce2d1c7c5d3c1))
* **release-prep:** record decisions and phase completions in a shared state file ([b7218ec](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b7218ecdfedc0edc7532261a72d5e7bf53fd0dcd))
* **release-prep:** record decisions and phase completions in a shared state file ([2017e1b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/2017e1b655bdbcff1909501902243d180a16a349))
* route ADRs to YaleSites-Internal instead of product repos ([12e65ea](https://github.com/yalesites-org/yalesites-claude-plugins/commit/12e65eadf1854cb7812ba68b706b0c9e3d575ad3))
* route ADRs to YaleSites-Internal instead of product repos ([a00d693](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a00d693422e89fd6cbb06e62bf1b48b94e1e772d))
* **router:** add a weekday router for phase hand-offs and owed follow-ups ([75538fc](https://github.com/yalesites-org/yalesites-claude-plugins/commit/75538fc5e6cae5aad47583dc69b26fbac04da44b))
* **router:** add the router routine and scope features as phased parent issues ([b1e79a8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b1e79a8c6ccd3f8f28a72698e069e0709daacaee))
* **router:** gate the hand-offs into Development and Docs ([da3bc3a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/da3bc3a0897a087103b076f35efd2dbd58c25b2f))
* **router:** give Communications a 20-day stuck clock and skip epics ([c20fd1b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c20fd1b48b17be63071291d36a095e345cf4cdc1))
* **router:** keep a Stage field on the board so Monday is one grouped view ([f0b3e76](https://github.com/yalesites-org/yalesites-claude-plugins/commit/f0b3e769bbf8afcd76ae2fede4bd0a82ddf89669))
* **router:** keep Communications out of the Monday agenda counts ([889badb](https://github.com/yalesites-org/yalesites-claude-plugins/commit/889badb46a055c900a6f6aa6183d40beae4e90ab))
* **router:** open Monday's brief with the meeting agenda and label gated phases ([3eca2ab](https://github.com/yalesites-org/yalesites-claude-plugins/commit/3eca2abb7670587bb019f03205b908757dc6bef3))
* **router:** post the brief to YaleSites-Internal[#1987](https://github.com/yalesites-org/yalesites-claude-plugins/issues/1987) ([040cdfd](https://github.com/yalesites-org/yalesites-claude-plugins/commit/040cdfd9a83968d529b07e235abf8ab0dca7d2a2))
* **router:** run Monday from one board view plus the brief ([68dfc43](https://github.com/yalesites-org/yalesites-claude-plugins/commit/68dfc436af57fea7a05d968ee7a862a23b4cb078))
* **ticket:** agents pause new pickups at the team's 25-multidev cap ([36ad3b5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/36ad3b5686de118f9f1e1faec4d4ea5657c16717))
* **ticket:** agents take a Hotfix with no milestone, and grooming still sets one ([dde127c](https://github.com/yalesites-org/yalesites-claude-plugins/commit/dde127ce270788e5eb58d006857b9c33643728e3))
* **ticket:** priority orders work inside a milestone, and every agent picks up in that order ([37c7b89](https://github.com/yalesites-org/yalesites-claude-plugins/commit/37c7b890538dd8f9e4d97c0d5ab2574f144eed7b))
* **ticket:** priority orders work inside a milestone, and every agent picks up in that order ([1ab15e0](https://github.com/yalesites-org/yalesites-claude-plugins/commit/1ab15e0ebe5f908d9ef864e847b5fcb5fc415a1e))
* **ticket:** retire Size and set Risk when grooming ([6f661cc](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6f661ccc17454975e900dadb104c797e1efd5bc4))
* **ticket:** retire Size and set Risk when grooming ([44cd7df](https://github.com/yalesites-org/yalesites-claude-plugins/commit/44cd7dfe5caa56574eed12edb801135363acab02))
* **ticket:** route feature requests from non-groomers through an intake stub ([ff98002](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ff980021b530ad717ee6ebba4b563fd943afbbab))
* **ticket:** scope a feature as a parent issue, not an epic ([b3d78bf](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b3d78bfe79fa3e6b5c7e0d0599c94dd25ea0afb4))
* **ticket:** scope features as phased epics and add decision and follow-up blocks ([cedb1a8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/cedb1a859e3d96a2486d8fa4d9ade3f452da34ce))
* **ticket:** set board fields in one cheap write, and ask before giving UX to April ([281f8a5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/281f8a5c99d3fc02939063482202d7868f5bd7f4))
* **ticket:** set board fields in one cheap write, and ask before giving UX to April ([8d1dc29](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8d1dc29adee04169b5237f61be4fa81c78ea739a))
* **web-content:** add docs screenshot rules ([36150a9](https://github.com/yalesites-org/yalesites-claude-plugins/commit/36150a96f7d41a6cfbe5384fafd936f69b0ae790))
* **web-content:** fourth review round on the docs screenshot rules ([7cccb69](https://github.com/yalesites-org/yalesites-claude-plugins/commit/7cccb695e6f5e3f48bd9782e30130c5732dee966))
* **web-content:** sixth review round on the docs screenshot rules ([8409631](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8409631ebddf9265e30d74256681e7162d542e2f))
* **web-content:** third review round on the docs screenshot rules ([5dba6df](https://github.com/yalesites-org/yalesites-claude-plugins/commit/5dba6df52dac021b0e35be12a0b6918598d2e8f2))
* **yalesites-docs-board:** review batches of docs changes beside the live page ([00af529](https://github.com/yalesites-org/yalesites-claude-plugins/commit/00af529e8e20c88e6e553c6a53314ff74943d21b))
* **yalesites-docs-board:** review batches of docs changes beside the live page ([c46b17a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/c46b17a74987767fa48dea17bb544a5c0fc74331))
* yalesites-portfolio skill from the 2026-10 live-site crawl, with consumer-skill pointers ([4bad4f5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/4bad4f5aa987d8601381ff24d14cb087e8a0db30))
* **yalesites-pr:** make the ADR check its own step and share the convention ([bd4329f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/bd4329f3ffb4afaac91da6c70fcb049734eb7fed))
* **yalesites-product:** consult portfolio usage data in ticket, pr-feedback, migration-assessment, ux-research ([b19a71d](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b19a71d96fd5c25dac76d666a4407eadb4338c18))
* **yalesites:** portfolio skill references from the 2026-10 crawl, page-build and web-content pointers ([da22f5e](https://github.com/yalesites-org/yalesites-claude-plugins/commit/da22f5ee79c7d74ab6fece9c78eb52f8216b92cd))


### Bug Fixes

* **docs-board,release-prep:** keep ticked rows, record failed Done writes, hold partial tickets ([dcc675c](https://github.com/yalesites-org/yalesites-claude-plugins/commit/dcc675c98f67c658317c8105b2d48d044c0be754))
* **pr-feedback:** address review on kept test content and board links ([0455d11](https://github.com/yalesites-org/yalesites-claude-plugins/commit/0455d11dcd591a991494b249d966add799166e25))
* **pr-feedback:** gate user reuse on the PR's own multidev ([ed85e6c](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ed85e6c08f0d38a286f66a9521869daf67201b70))
* **pr-feedback:** group siblings from every open PR, keep packetId on fail, read naive stamps as UTC ([a95f6f8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a95f6f8d9ca46fcef137a5452f712ef6f5a9f313))
* **pr-feedback:** hand out a claim token and refuse writes from a run that lost it ([a547697](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a547697ece11badf0f80bbb5fa12e6a41639211a))
* **pr-feedback:** keep and reuse only on the PR's own multidev ([94addc6](https://github.com/yalesites-org/yalesites-claude-plugins/commit/94addc6953a7056cff8f6e8e44a3ffff9432ca25))
* **pr-feedback:** key cleanup on the environment column in .created ([b280a2b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b280a2bb4707392f965f25781313b77295f88e6d))
* **pr-feedback:** make prep claims atomic, scope-aware, and safe to reuse ([01da900](https://github.com/yalesites-org/yalesites-claude-plugins/commit/01da9001673f5ce577537dc5623f783fbde62631))
* **pr-feedback:** print the port the review board server bound ([2646ae5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/2646ae5e6f9e942ab30b81332ce33663c47232aa))
* **pr-feedback:** prove reuse ownership by role, cover aborted runs ([417f9cf](https://github.com/yalesites-org/yalesites-claude-plugins/commit/417f9cfab88f00a52de3c7e54a3f19d881cb69d2))
* **pr-feedback:** read the other UICL approval across every review page ([54feeac](https://github.com/yalesites-org/yalesites-claude-plugins/commit/54feeacffd0e1b53dd0da5f6aa941cdba03afe30))
* **pr-feedback:** refuse cross-site posts to the review board and let it serve other boards ([8c7017a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8c7017abafe2ae157f0e284bda96a88f2f7409fa))
* **pr-feedback:** refuse ready and fail past the claim TTL, keep scope on failed entries ([6ce44c2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6ce44c2c42b4c95ce503a09f8c95ac51499dd3bf))
* **pr-feedback:** resolve the answers POST folder through packet_file ([6f96d00](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6f96d003a59d230d39ed599ae2452975871c2dbc))
* **pr-feedback:** rule on every unit, and catch before-merge edits in the reviewer's own read ([bdde8d8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/bdde8d86e13f20ff249aa16ff11520b4b87c1854))
* **pr-feedback:** stop an empty related list printing 0 in the About panel ([bba89c5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/bba89c56028e3b865e8c644f1228b2be5e95319e))
* **pr-feedback:** stop guessing rulings, and drop overrides when answers change ([ae77c5e](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ae77c5e14c1a747c87325d5cf31fd40da82c6795))
* **pr-feedback:** version packet folders, settle the whole claim, refuse a corrupt status file ([3cc7942](https://github.com/yalesites-org/yalesites-claude-plugins/commit/3cc7942bc6839a8427573275fc7703ce263863b3))
* **pr-feedback:** wait for board answers with Monitor, not a sleep loop ([12aa0af](https://github.com/yalesites-org/yalesites-claude-plugins/commit/12aa0afa451fb2396c89c66d83b4d8850b22bdad))
* **rc-domino-hunt:** check the log baseline and keep weights from adding rows ([8c6a2a1](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8c6a2a16320cc1354cb01f72462305c2c45e9f7d))
* **rc-domino-hunt:** give --hotfix its own Step 1 path ([af95a5e](https://github.com/yalesites-org/yalesites-claude-plugins/commit/af95a5ea0d19e2e1b189efdd6df88a0de180af34))
* **release-prep:** ask before Phase 8 writes the publish ticket ([1880b2a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/1880b2a17133fb4a049ed60b7d2f450e8ea6bb71))
* **release-prep:** hold shared nodes, walk satellite pins, route published docs by board status ([ffdef7b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ffdef7b161db650c87be82556dad948d82144371))
* **release-prep:** strip the page suffix before the Phase 8 milestone lookup ([d295ee6](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d295ee60eeb1edd691dcadbcf917ebf33114ab34))
* **release-prep:** use a recorded phase in the state-file example ([dcf0430](https://github.com/yalesites-org/yalesites-claude-plugins/commit/dcf0430c02dbc8fb8b7fb3f0d438c6766371d597))
* **router:** keep the daily brief from @-mentioning anyone ([9cf5921](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9cf59216dd8371e8b3ebc024f73ebce8fcc689c4))
* **ticket,release-prep:** count merges to staging and epic branches as done ([aa284bc](https://github.com/yalesites-org/yalesites-claude-plugins/commit/aa284bcf7e18f41ffeefa00e018b5af3089f6105))
* **ticket,release-prep:** count merges to staging and epic branches as done ([e6c1321](https://github.com/yalesites-org/yalesites-claude-plugins/commit/e6c1321a5ea99f29bad91776183ba2aea24ba651))
* **ticket:** count only dated release milestones as current and next ([debb6f7](https://github.com/yalesites-org/yalesites-claude-plugins/commit/debb6f79809023489912d44a3d4a7953f00d1e8b))
* **ticket:** define follow-up inline instead of pointing to a missing file ([870b86f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/870b86f40ab11f8a22a898f056bda10fd8c2d143))
* **yalesites-docs-board:** capture bare container text, diff code and tables by line, re-approve after a failed build ([d8c1f89](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d8c1f89de69b1070b59ca7d6148f30d4bc6e01c3))
* **yalesites-docs-board:** capture hidden panels, pad render, stem plurals first, share the id rule ([46690fb](https://github.com/yalesites-org/yalesites-claude-plugins/commit/46690fba5d5ee85bf5291b7bd7ea607c5b78a292))
* **yalesites-docs-board:** lock built items, stem bare verbs, keep render and refresh honest ([a7dcbf2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a7dcbf2d9ad0d036f8848cbe4d2cea206749cc90))
* **yalesites-docs-board:** lock the right item across packets, keep list and code structure, survive a sitemap outage ([dd9dd83](https://github.com/yalesites-org/yalesites-claude-plugins/commit/dd9dd83cedde15280ddd2fffe78c779f45273154))
* **yalesites-docs-board:** make split-md round-trip, check the capture host, and loosen the stemmer ([441422f](https://github.com/yalesites-org/yalesites-claude-plugins/commit/441422fb4179a5a305e5639f212f95c05c9cb3f9))
* **yalesites-docs-board:** match split_md fences, class each diffed paragraph line, mark quotes on edit cards ([fcc31b8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/fcc31b8d5d82b4c99267483d97cfdad8c38a9ac0))
* **yalesites-docs-board:** never rebuild a published ticket ([60d013b](https://github.com/yalesites-org/yalesites-claude-plugins/commit/60d013b97f9807c2776ebd24f8f1b8ef6a9498e8))
* **yalesites-docs-board:** share pr-feedback's server, mark quotes in text nodes, wait with Monitor ([71b5188](https://github.com/yalesites-org/yalesites-claude-plugins/commit/71b518854a56df0daac3c59be3d0283a6a710605))
* **yalesites-product:** guard yalesites-portfolio pointers when the skill is absent ([9ee7766](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9ee7766a273bcfb5de5a7e1f7a4c6b6e74f21e3d))
* **yalesites-product:** point the recreate step at the PR's preview, add Step 1c to the Quality Bar ([0cafa1d](https://github.com/yalesites-org/yalesites-claude-plugins/commit/0cafa1d8f31c03c4776f6ddb49e7bba087bf7cb9))
* **yalesites-product:** read Top sites from block-usage, keep live sites as reference only ([0e8c675](https://github.com/yalesites-org/yalesites-claude-plugins/commit/0e8c675870dcc55273813ef2fded32260437a890))
* **yalesites-product:** stop pointing page builders at the selector-order block sequences ([e6bb3c7](https://github.com/yalesites-org/yalesites-claude-plugins/commit/e6bb3c73a336b5275a992786845448732418213a))
* **yalesites-pr:** one ADR definition, safe companion checkouts, reruns ([550f59a](https://github.com/yalesites-org/yalesites-claude-plugins/commit/550f59a91366777ee859f60777cf36411d89d450))


### Documentation

* **pr-feedback:** frame the whole component in a clip, sized from the element ([8091bd0](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8091bd0f8ead2459235f10f167f4b1341e7ca528))
* **pr-feedback:** label compare sides by what differs, with a legend in the subtitle ([85a6af2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/85a6af2871f40b092ad0a36fe9c94c2c67304a81))
* **pr-feedback:** order prep steps, keep the claim token, archive instead of delete ([aeb4dd3](https://github.com/yalesites-org/yalesites-claude-plugins/commit/aeb4dd31f0c2bd1d84276e1a8a7c92868f36028c))
* **pr-feedback:** point batch and prep mode at the lead-in, not the About panel ([14eeac6](https://github.com/yalesites-org/yalesites-claude-plugins/commit/14eeac6203a12c41daa3fb9a33b6e384e58cca97))
* **pr-feedback:** replace an existing packet link with ln -sfn ([877896c](https://github.com/yalesites-org/yalesites-claude-plugins/commit/877896c69d440b6a421b6217709f0066d694d565))
* **pr-feedback:** skip the board check in a prep run, version packets, clean up after a dead run ([382d386](https://github.com/yalesites-org/yalesites-claude-plugins/commit/382d3862f9231803e60c2b2627d360ea9960cdd8))
* **ticket:** match the label set after the 2026-10-28 cleanup ([56fd635](https://github.com/yalesites-org/yalesites-claude-plugins/commit/56fd63553e06067217793fb3945b675fa5d704d4))
* **ticket:** say the Docs phase child waits for its gate, not the router ([b940a48](https://github.com/yalesites-org/yalesites-claude-plugins/commit/b940a4890b9b75ecd9646617f7dd7ab4a169aa28))
* **web-content:** add docs screenshot rules ([5bc1103](https://github.com/yalesites-org/yalesites-claude-plugins/commit/5bc11034ad82ac751fc48c14d7187563647e886b))
* **web-content:** address review on the docs screenshot rules ([8fa10d8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8fa10d8c95071bdc2417188dbf1d5ce5e5e812dd))
* **web-content:** release-prep retakes placeholders and hands them to the user ([d0414c0](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d0414c0d84739a7f434988bd1d60853f12941b44))
* **web-content:** second review round on the docs screenshot rules ([7ce3b86](https://github.com/yalesites-org/yalesites-claude-plugins/commit/7ce3b86123c8191e2fd68e5ad6fbcd0ffb431e36))
* **yalesites-docs-board:** skip tickets already built on later board rounds ([4e634f8](https://github.com/yalesites-org/yalesites-claude-plugins/commit/4e634f8e974ffc94a29bfc93eb0009fcc85e9777))

## [0.15.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.14.0...yalesites-product-v0.15.0) (2026-10-05)


### Features

* **pr-feedback:** ask held calls on a local review board ([#51](https://github.com/yalesites-org/yalesites-claude-plugins/issues/51)) ([ef3bc28](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ef3bc28ac4f9c26ce04e858c2d27dc8a2b93a318))
* **pr-feedback:** record short clips of key interactions and play them on the review board ([#55](https://github.com/yalesites-org/yalesites-claude-plugins/issues/55)) ([ff83d62](https://github.com/yalesites-org/yalesites-claude-plugins/commit/ff83d625d0220334c88136fbbd7c9491feac767b))
* **yalesites-product:** add github-screenshots skill for YaleSites-Internal tickets ([#52](https://github.com/yalesites-org/yalesites-claude-plugins/issues/52)) ([6cef118](https://github.com/yalesites-org/yalesites-claude-plugins/commit/6cef118b978188e7df5592350d011ceebae84e33))


### Bug Fixes

* **ticket:** set board fields only via gh and read them back ([#56](https://github.com/yalesites-org/yalesites-claude-plugins/issues/56)) ([d2817f5](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d2817f532d9b7b1923f0dfdeb2d5a98ab7a511a1))

## [0.14.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.13.0...yalesites-product-v0.14.0) (2026-09-30)


### Features

* **yalesites-product:** add yalesites-page-build skill and a freshness audit for page edits ([#49](https://github.com/yalesites-org/yalesites-claude-plugins/issues/49)) ([290861c](https://github.com/yalesites-org/yalesites-claude-plugins/commit/290861c9d178f69be90d0f014fda403e0d7d6e70))


### Bug Fixes

* **pr-feedback:** drive Layout Builder through the modal, not direct URLs ([#48](https://github.com/yalesites-org/yalesites-claude-plugins/issues/48)) ([a9626f4](https://github.com/yalesites-org/yalesites-claude-plugins/commit/a9626f4e94ee1224f20c332ff85d6a553e3f7e33))

## [0.13.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.12.0...yalesites-product-v0.13.0) (2026-09-29)


### Features

* **pr-feedback:** drive the test plan in a browser and cover the blast radius ([d0e3b8d](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d0e3b8dee208eb6b5126a0a5d679e1cf4565bed3))
* **pr-feedback:** drive the test plan in a browser and cover the blast radius ([4e34c54](https://github.com/yalesites-org/yalesites-claude-plugins/commit/4e34c5499b6da25bc04df1a1a76ca74673d9c69a))
* **pr-feedback:** make the browser run required on every yalesites-project review ([fa4cdf3](https://github.com/yalesites-org/yalesites-claude-plugins/commit/fa4cdf30893e4fdf033d6cfd5d8ae478fcc43c9a))
* **pr-feedback:** start row 1 from the brief's regression surface ([8f9db33](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8f9db33226c726071c518e02f45832d0a6252df4))
* **yalesites-product:** add yalesites-web-content skill ([5145798](https://github.com/yalesites-org/yalesites-claude-plugins/commit/5145798a13db758a9744f4108efebeb3498e2bbd))


### Bug Fixes

* **pr-feedback:** address review on the drive-it path ([d9c43ca](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d9c43caea49d98c085721d3727e7965713377f57))
* **pr-feedback:** harden the drive-it path after two trial runs ([d547dd2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/d547dd249076bdd23d2b18c57cb6e94691007300))
* **pr-feedback:** never approve a review that asks for changes ([8b5a8d2](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8b5a8d2085fcff0012f10fec473c7b62ddd651ce))
* **pr-feedback:** never approve a review that asks for changes ([8c674f1](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8c674f1543ae1b66c6b43bf8805e44e899560433))

## [0.12.0](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.11.1...yalesites-product-v0.12.0) (2026-09-23)


### Features

* **backlog-hygiene:** add read-only backlog audit skill ([43f2c41](https://github.com/yalesites-org/yalesites-claude-plugins/commit/43f2c41c90a988dde6449176fcb314bc324f28e1))
* **yalesites-product:** retire the ready for release status in ticket and release-prep ([8a2ae7e](https://github.com/yalesites-org/yalesites-claude-plugins/commit/8a2ae7e83bbf20b851c97f1533c0e3907a9c7f23))
* **yalessites-migration:** Add a migration-assessment skill ([88bb453](https://github.com/yalesites-org/yalesites-claude-plugins/commit/88bb453a035e6a2178327951720127a0c24e085c))


### Bug Fixes

* **pr-feedback:** add design to Mike's reviewer roles row ([4a4cc68](https://github.com/yalesites-org/yalesites-claude-plugins/commit/4a4cc68a1da2b83cdfc0190b5027b82672813ab3))
* **release-prep:** correct Phase 7 write mechanics and add unmilestoned sweep ([4c1c1ce](https://github.com/yalesites-org/yalesites-claude-plugins/commit/4c1c1ced01263386512e66ea26af93286c989c4a))
* **ticket:** use status:to-do in the trigger label fallback example ([009a108](https://github.com/yalesites-org/yalesites-claude-plugins/commit/009a108f47ecf924b66be96aa7bc050a1e74e78f))

## [0.11.1](https://github.com/yalesites-org/yalesites-claude-plugins/compare/yalesites-product-v0.11.0...yalesites-product-v0.11.1) (2026-09-23)


### Bug Fixes

* **yalesites-product:** add dblanken-yale to reviewer role map ([24af8c0](https://github.com/yalesites-org/yalesites-claude-plugins/commit/24af8c0bc70185686fb718e4d67a8b452b635bbe))
* **yalesites-product:** add dblanken-yale to reviewer role map ([9796953](https://github.com/yalesites-org/yalesites-claude-plugins/commit/9796953bff2c9edf829c2137a5f0f8c66a190e54))
