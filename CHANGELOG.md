# CHANGELOG

<!-- version list -->

## v11.0.0 (2026-12-27)

### Features

- **checks**: Allow pytest.mark.parametrize
  ([`3757219`](https://github.com/justmatias/mstack/commit/37572196dfb14b2bfd31b4ad4b799ab32b832195))

### Breaking Changes

- **checks**: The no-parametrized-test check is gone. Remove it from any pack_overrides entry that
  names it.


## v10.6.0 (2026-12-27)

### Features

- **rules**: Limit test growth in the testing rule
  ([`f5e9b6b`](https://github.com/justmatias/mstack/commit/f5e9b6b8bdbd3d3888476668b6c2e144240ee879))

- **skills**: Keep tests within a budget in lean and lean-review
  ([`4208a2b`](https://github.com/justmatias/mstack/commit/4208a2b91abfb23013974d2559d77c7e28772a78))


## v10.5.0 (2026-12-27)

### Features

- **rules**: Wrap commit message body lines at 72 characters
  ([`024c12e`](https://github.com/justmatias/mstack/commit/024c12e6c1d39184f31321fff8d3abd3526e667e))

- **skills**: Refine lean-review docstring and test-skip guidance
  ([`efb1a33`](https://github.com/justmatias/mstack/commit/efb1a33035356c61adb37cf2b4df21baf7e96eb3))


## v10.4.0 (2026-12-25)

### Features

- **skills**: Mark externally blocked ship runs with a label
  ([`b686a14`](https://github.com/justmatias/mstack/commit/b686a1448210fa9a617ace4c017c35871bae89ed))


## v10.3.0 (2026-12-24)

### Features

- **setup**: Link Claude Code skills to the shared skills folder
  ([`ee7a46d`](https://github.com/justmatias/mstack/commit/ee7a46d76f488fc1f3e8ecde583fe1b5b2af1a56))


## v10.2.0 (2026-12-24)

### Features

- **skills**: Label issues in organization repos you administer
  ([`bcf230c`](https://github.com/justmatias/mstack/commit/bcf230c3448cfca803c2915cbb9e9f062194f822))

- **skills**: Show a ship run's status with issue labels
  ([`44ff731`](https://github.com/justmatias/mstack/commit/44ff7317121a974cc9c02e0e908ad5ea218f0971))


## v10.1.0 (2026-12-24)

### Chores

- **deps-dev**: Bump pyyaml from 6.0.4 to 6.0.5
  ([#146](https://github.com/justmatias/mstack/pull/146),
  [`e1033a8`](https://github.com/justmatias/mstack/commit/e1033a88d5b346b5c238b10e740937fae3e23a66))

### Features

- **setup**: Scope Claude Code rules with paths
  ([`1029788`](https://github.com/justmatias/mstack/commit/1029788935c532ea38da9469048ec2ee75e6a6e9))

### Refactoring

- **rules**: Group rules by language
  ([`cf9bfbd`](https://github.com/justmatias/mstack/commit/cf9bfbd138d0a644f74dd7de07103f1ff9104e28))


## v10.0.0 (2026-12-24)

### Refactoring

- Remove mstack CLI, guards, and tests
  ([`cb2282c`](https://github.com/justmatias/mstack/commit/cb2282cd18d05286ad1b9dca0b1451a1d2b8170e))


## v9.22.1 (2026-12-24)

### Bug Fixes

- **skills**: Let ship start every skill it runs
  ([`ecbd851`](https://github.com/justmatias/mstack/commit/ecbd851fe9ed34d5a0b767840cb92fbe7a99eafc))

### Code Style

- Format the ship skills test
  ([`ee9c6cf`](https://github.com/justmatias/mstack/commit/ee9c6cf8f82e14405914e65b8c5361b532f7e2f2))

### Testing

- Name the ship skills test by its condition
  ([`e217047`](https://github.com/justmatias/mstack/commit/e21704761b2538037ba63ea744c04fa7e4c506a2))


## v9.22.0 (2026-12-24)

### Bug Fixes

- **skills**: Remove stale examples from ship
  ([`dbd51a1`](https://github.com/justmatias/mstack/commit/dbd51a1bce30c1f117c32c5d013a9e2892ea4c7b))

### Features

- **skills**: Let the user pick the models ship uses
  ([`1c59630`](https://github.com/justmatias/mstack/commit/1c59630fecdf2be573f8b05d2ca8e659bc6f6f07))

- **skills**: Make ship independent of the harness
  ([`5ddf525`](https://github.com/justmatias/mstack/commit/5ddf525ad26a995d7aca107ff465046c1c761121))

- **skills**: Prompt for ship models with the harness picker
  ([`0311334`](https://github.com/justmatias/mstack/commit/0311334dff01b1f3f651209394be46c41cc7089e))

### Refactoring

- **guards**: Drop model and effort from mstack skill frontmatter
  ([`af570bf`](https://github.com/justmatias/mstack/commit/af570bf94ed463053f61e1bc69e27b1ae23470d0))


## v9.21.0 (2026-12-24)

### Bug Fixes

- **skills**: Rebuild in ship when the base moves under a build
  ([`e147a68`](https://github.com/justmatias/mstack/commit/e147a686a167b0b10e5d08f0b8622919ebc7b5b3))

### Features

- **guards**: Accept model and effort in skill frontmatter
  ([`0eb47f6`](https://github.com/justmatias/mstack/commit/0eb47f6aff772b730517e73b7f67cec942bbe9e8))

- **skills**: Replace full-send and full-stop with ship
  ([`ea4d24d`](https://github.com/justmatias/mstack/commit/ea4d24d401755d76a9522fd16f09d333514bbf6e))

- **skills**: Wait with the T3 Code watcher in babysit-pr
  ([`716eab7`](https://github.com/justmatias/mstack/commit/716eab7acf88d9883cf0e196f1d019f687020b1a))

### Refactoring

- **setup**: Find overlapping skills from their credits
  ([#140](https://github.com/justmatias/mstack/pull/140),
  [`59dfb90`](https://github.com/justmatias/mstack/commit/59dfb90708a5441c818a0e310b1975c9612d6562))


## v9.20.0 (2026-12-23)

### Documentation

- **skills**: Stop restating guidance already in linked skills
  ([#138](https://github.com/justmatias/mstack/pull/138),
  [`9d730cb`](https://github.com/justmatias/mstack/commit/9d730cb263f4a08b5ea759cd46b11ffab117a3be))

### Features

- **skills**: Remove blast-radius, tdd and to-questionnaire
  ([`4ac7904`](https://github.com/justmatias/mstack/commit/4ac79040a803aa5b7619c6ac6efa759297d320a6))

- **skills**: Replace rework-prompt with rework
  ([`5e994e2`](https://github.com/justmatias/mstack/commit/5e994e2c6e8a942d2232bd74f3d353af5ac51fd7))

### Refactoring

- **skills**: Group skills by when they are used
  ([`e40ca55`](https://github.com/justmatias/mstack/commit/e40ca552fe8423983d13fea0724e56c85ecc27e6))

- **skills**: Move rework to shipping
  ([`3ac4b00`](https://github.com/justmatias/mstack/commit/3ac4b00ee28a90aa11fa1daa5195a1b6f97cf748))

- **skills**: Move to-issues to productivity
  ([`0e23ae6`](https://github.com/justmatias/mstack/commit/0e23ae6c88d226e3e0cdcf35dfe8e03e1f387126))


## v9.19.0 (2026-12-23)

### Features

- **skills**: Add to-questionnaire and codebase-design
  ([`05fa057`](https://github.com/justmatias/mstack/commit/05fa0573084bfffc299b3f957ca65932b97353f3))


## v9.18.0 (2026-12-20)

### Features

- **rules**: Review dataclass initializer boilerplate
  ([`cdafa95`](https://github.com/justmatias/mstack/commit/cdafa95d2c6639704366dd202c9d8ecf8eec4539))


## v9.17.0 (2026-12-19)

### Features

- **skills**: Remove leave-pr-comments skill
  ([`14b966a`](https://github.com/justmatias/mstack/commit/14b966aeb5daf1dcc665c027cb9ea0807c12e1c8))


## v9.16.0 (2026-12-19)

### Bug Fixes

- **rules**: Flag triple-quoted names in the usefixtures check
  ([`585dd3d`](https://github.com/justmatias/mstack/commit/585dd3d64f7fe311e31db850eaf54710ab68848a))

### Features

- **rules**: Flag value fixtures applied with usefixtures
  ([`ce1d74a`](https://github.com/justmatias/mstack/commit/ce1d74a9029f1d9870c10c9f573a6cbd3b2113a9))


## v9.15.0 (2026-12-18)

### Features

- **rules**: Flag dynamic imports that boundary checkers miss
  ([`fa2311f`](https://github.com/justmatias/mstack/commit/fa2311fd3ecbfc49a0ab5f8566a9b25833b7c42d))


## v9.14.0 (2026-12-16)

### Features

- **rules**: Add use-typing-self check
  ([`70ab5d2`](https://github.com/justmatias/mstack/commit/70ab5d268d78b8a62018c36e11373b6468bf1fd5))


## v9.13.0 (2026-12-16)

### Documentation

- **skills**: Tighten open-pr lead wording
  ([`34b221c`](https://github.com/justmatias/mstack/commit/34b221c28e59ec6fc171931741b4b3a5fe8cfb42))

### Features

- **skills**: Lead open-pr descriptions with a plain summary
  ([`cd5646d`](https://github.com/justmatias/mstack/commit/cd5646d06972747bb76a3147fd89a46a86958435))


## v9.12.0 (2026-12-16)

### Features

- **skills**: Add rework-prompt for PR rework prompts
  ([`6e5ea15`](https://github.com/justmatias/mstack/commit/6e5ea153dbd8033b0ef6f663442a40f8b3534510))


## v9.11.0 (2026-12-16)

### Features

- **skills**: Simplify work items against their requirements in lean
  ([`0a5dbd2`](https://github.com/justmatias/mstack/commit/0a5dbd24cfb3e039dcd9a66d3ef37ac336be1c89))


## v9.10.0 (2026-12-15)

### Features

- **testing**: Enforce fixture-based environment patches and fake clocks
  ([`12a288d`](https://github.com/justmatias/mstack/commit/12a288dd3277fa00c62934516d24ebfb152e0942))


## v9.9.1 (2026-12-14)

### Bug Fixes

- **doctor**: Register shared skills in Antigravity manifest
  ([`6fac217`](https://github.com/justmatias/mstack/commit/6fac2171949a61e5f786e6edb3db213680641f41))

### Documentation

- **takeover**: Comment before closing a superseded PR
  ([#126](https://github.com/justmatias/mstack/pull/126),
  [`dadd412`](https://github.com/justmatias/mstack/commit/dadd412529fab9db424cf2edafb020895674456d))

### Refactoring

- **setup**: Remove editor hooks and rulepack installation
  ([#125](https://github.com/justmatias/mstack/pull/125),
  [`605d798`](https://github.com/justmatias/mstack/commit/605d798c05595aad09f1301f3540a50a7b57d7e0))


## v9.9.0 (2026-12-14)

### Chores

- **config**: Sync hookpin pins with uv.lock ([#119](https://github.com/justmatias/mstack/pull/119),
  [`82b0e26`](https://github.com/justmatias/mstack/commit/82b0e261d0f486383727f3c4ca38489788f44a3c))

- **deps-dev**: Bump types-pyyaml ([#119](https://github.com/justmatias/mstack/pull/119),
  [`82b0e26`](https://github.com/justmatias/mstack/commit/82b0e261d0f486383727f3c4ca38489788f44a3c))

- **deps-dev**: Bump types-pyyaml from 6.0.12.20261122 to 6.0.12.20261206
  ([#119](https://github.com/justmatias/mstack/pull/119),
  [`82b0e26`](https://github.com/justmatias/mstack/commit/82b0e261d0f486383727f3c4ca38489788f44a3c))

### Continuous Integration

- **hookpin**: Autofix stale pins on pull requests
  ([#122](https://github.com/justmatias/mstack/pull/122),
  [`b947e23`](https://github.com/justmatias/mstack/commit/b947e2315bc6a178884544e5f127292d0a37c31a))

### Features

- **doctor**: Add Gemini CLI and Antigravity as the gemini target
  ([`3544a13`](https://github.com/justmatias/mstack/commit/3544a138d27b2aed3a4c85d8c45a88c41ba012ed))

### Refactoring

- **doctor**: Make flagged signatures keyword-only
  ([`9432f00`](https://github.com/justmatias/mstack/commit/9432f00e90131c289cdac623e6741e8b07b4b6df))


## v9.8.0 (2026-12-13)

### Bug Fixes

- **rules**: Match qualified custom model bases in field comments
  ([`fa1bdbc`](https://github.com/justmatias/mstack/commit/fa1bdbc320fe0e6f9602b29e715d0e43741fa294))

- **rules**: Skip directives and qualified ClassVar in field comments
  ([`b258674`](https://github.com/justmatias/mstack/commit/b25867484c66ce15a9317fb0e0db6e00257742ec))

### Features

- **rules**: Add no-model-field-comment check
  ([`5574871`](https://github.com/justmatias/mstack/commit/5574871c4feda37f5a732cde7fc2f72d1832bc05))


## v9.7.0 (2026-12-12)

### Documentation

- **guidance**: Sync local agent preferences ([#118](https://github.com/justmatias/mstack/pull/118),
  [`74eb374`](https://github.com/justmatias/mstack/commit/74eb3741ee50a05365a3520095bd7b8e0072fb34))

### Features

- **skills**: Add takeover skill for finishing others' PRs
  ([`c38774e`](https://github.com/justmatias/mstack/commit/c38774eadc154d5f6b3279fd27a4252d1ae75938))


## v9.6.0 (2026-12-09)

### Continuous Integration

- Remove portability checks ([#116](https://github.com/justmatias/mstack/pull/116),
  [`ff34503`](https://github.com/justmatias/mstack/commit/ff345032b5727d00b205030decd499ab0f7510dc))

### Features

- **skills**: Add codebase architecture improvement guide
  ([`59174af`](https://github.com/justmatias/mstack/commit/59174af66ff71a131a3cebdda08e31562a29a13c))


## v9.5.0 (2026-12-08)

### Documentation

- **reflect**: Require testing a lint candidate before prose
  ([#113](https://github.com/justmatias/mstack/pull/113),
  [`acb0f69`](https://github.com/justmatias/mstack/commit/acb0f69abf73a938a4151d69d68c8932f628fdd4))

- **rules**: Clarify runtime settings and pytest setup
  ([#113](https://github.com/justmatias/mstack/pull/113),
  [`acb0f69`](https://github.com/justmatias/mstack/commit/acb0f69abf73a938a4151d69d68c8932f628fdd4))

- **rules**: Define runtime settings and boolean switches
  ([#113](https://github.com/justmatias/mstack/pull/113),
  [`acb0f69`](https://github.com/justmatias/mstack/commit/acb0f69abf73a938a4151d69d68c8932f628fdd4))

- **rules**: Show environment fixtures on tests
  ([#113](https://github.com/justmatias/mstack/pull/113),
  [`acb0f69`](https://github.com/justmatias/mstack/commit/acb0f69abf73a938a4151d69d68c8932f628fdd4))

### Features

- **agents**: Add codebase audit reviewer
  ([`6c26c0e`](https://github.com/justmatias/mstack/commit/6c26c0e4175db19bb3eeef52a69895fb66efe483))


## v9.4.0 (2026-12-08)

### Bug Fixes

- **rules**: Review bare sibling imports
  ([`10b8cc9`](https://github.com/justmatias/mstack/commit/10b8cc9630be75ff9c472d4034b7fa7a4898b331))

### Features

- **rules**: Add advisory for deep Python package imports
  ([`114a50b`](https://github.com/justmatias/mstack/commit/114a50b45352b52c18ccac701823e38d10be7843))

### Refactoring

- **rules**: Colocate the import advisory helper
  ([`25fdde5`](https://github.com/justmatias/mstack/commit/25fdde50326bde448144c7ae7e819f857fd8d726))

- **rules**: Load review warnings in standard lint
  ([`68a2a40`](https://github.com/justmatias/mstack/commit/68a2a40a0925e4182626dab6c94f683070a1ea87))

- **rules**: Move the import scanner into lint helpers
  ([`cb47b2b`](https://github.com/justmatias/mstack/commit/cb47b2bcb99cf832255a9a61bad2336ccbac4b99))

### Testing

- **rules**: Remove the import helper integration test
  ([`f671631`](https://github.com/justmatias/mstack/commit/f67163157df96b544f37a9a3e6966ab5a61890dd))


## v9.3.0 (2026-12-07)

### Bug Fixes

- **deps**: Update filelock to address security advisories
  ([#110](https://github.com/justmatias/mstack/pull/110),
  [`c402d8c`](https://github.com/justmatias/mstack/commit/c402d8c9a0841018c00c01bb0805dcf612d1a60c))

- **lint**: Reject blank pytest skip and xfail reasons
  ([#110](https://github.com/justmatias/mstack/pull/110),
  [`c402d8c`](https://github.com/justmatias/mstack/commit/c402d8c9a0841018c00c01bb0805dcf612d1a60c))

- **lint**: Require meaningful pytest skip and xfail reasons
  ([#110](https://github.com/justmatias/mstack/pull/110),
  [`c402d8c`](https://github.com/justmatias/mstack/commit/c402d8c9a0841018c00c01bb0805dcf612d1a60c))

- **skills**: Require explicit agent text audit invocation
  ([`8cb2416`](https://github.com/justmatias/mstack/commit/8cb24160608ac83b2fd0abf5a6c4b71e3a720e1c))

### Documentation

- **rules**: Clarify Python review conventions
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

- **rules**: Prefer guard clauses to flatten the main path
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

- **rules**: Remove guidance duplicated by checks
  ([#110](https://github.com/justmatias/mstack/pull/110),
  [`c402d8c`](https://github.com/justmatias/mstack/commit/c402d8c9a0841018c00c01bb0805dcf612d1a60c))

- **rules**: Require keyword arguments for larger signatures
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

- **rules**: Use enums for shared closed sets
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

### Features

- **rules**: Add keyword-only signature advisory
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

- **skills**: Add blinded agent text audit workflow
  ([`ef18adb`](https://github.com/justmatias/mstack/commit/ef18adbc631a44ab97ba6648439613dfecb4213a))


## v9.2.1 (2026-12-07)

### Bug Fixes

- **deps**: Update filelock to address security advisories
  ([`0bb2909`](https://github.com/justmatias/mstack/commit/0bb2909068515696dcc1eaefc7f209fe9854196d))

- **lint**: Reject blank pytest skip and xfail reasons
  ([`c7c4697`](https://github.com/justmatias/mstack/commit/c7c46978a2021ed8bc2ae11fb8087b5723941912))

### Documentation

- **rules**: Clarify Python review conventions
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

- **rules**: Prefer guard clauses to flatten the main path
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

- **rules**: Remove guidance duplicated by checks
  ([`9f53690`](https://github.com/justmatias/mstack/commit/9f5369057f95a2de217c1088e587ad6da5cf65ae))

- **rules**: Require keyword arguments for larger signatures
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

- **rules**: Use enums for shared closed sets
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))

### Features

- **rules**: Add keyword-only signature advisory
  ([#109](https://github.com/justmatias/mstack/pull/109),
  [`52d3f1e`](https://github.com/justmatias/mstack/commit/52d3f1e593dc99999b7b6dd35df821b8cc8f1eba))


## v9.2.0 (2026-12-05)

### Documentation

- **skills**: Unify review criteria across workflows
  ([`3903120`](https://github.com/justmatias/mstack/commit/390312013d6544832aeb7b2fc9ef761ce646d2e7))

### Features

- **skills**: Route reflect findings to advisory warnings
  ([`31eaea8`](https://github.com/justmatias/mstack/commit/31eaea85ef5a7e8fb80269a4da086775937a8803))


## v9.1.0 (2026-12-04)

### Bug Fixes

- **setup**: Back up agents beside their folder, like rules
  ([#105](https://github.com/justmatias/mstack/pull/105),
  [`adeacba`](https://github.com/justmatias/mstack/commit/adeacba25d0a218a56a63f7f5a5ab4e7da74a7c8))

- **setup**: Stop agent backups loading as duplicate agents
  ([#105](https://github.com/justmatias/mstack/pull/105),
  [`adeacba`](https://github.com/justmatias/mstack/commit/adeacba25d0a218a56a63f7f5a5ab4e7da74a7c8))

### Features

- **doctor**: Report backups inside agents and rules folders
  ([#105](https://github.com/justmatias/mstack/pull/105),
  [`adeacba`](https://github.com/justmatias/mstack/commit/adeacba25d0a218a56a63f7f5a5ab4e7da74a7c8))

- **skills**: Vet open-source packages before hand-writing in lean
  ([`ec7ea5d`](https://github.com/justmatias/mstack/commit/ec7ea5d71bc8c57d660196e40cbeb5d630dd3996))

### Refactoring

- **skills**: Cut five long skills by 30% without losing steps
  ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the full-send skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the integrate skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the lean-review skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the review-loop skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the setup-mstack skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))


## v9.0.1 (2026-12-04)

### Bug Fixes

- **setup**: Back up agents beside their folder, like rules
  ([`53cca9f`](https://github.com/justmatias/mstack/commit/53cca9faa270fe90ba16099a79acf9f9958d0d76))

### Features

- **doctor**: Report backups inside agents and rules folders
  ([`21a09a2`](https://github.com/justmatias/mstack/commit/21a09a2949291fa29d632e32fd14292f0800f2fa))

### Refactoring

- **skills**: Cut five long skills by 30% without losing steps
  ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the full-send skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the integrate skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the lean-review skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the review-loop skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))

- **skills**: Slim the setup-mstack skill ([#104](https://github.com/justmatias/mstack/pull/104),
  [`e403f5f`](https://github.com/justmatias/mstack/commit/e403f5f73bf716612846fd10e4803b9f204e32b7))


## v9.0.0 (2026-12-04)

### Documentation

- **rules**: Name action fixtures for their direct action
  ([#100](https://github.com/justmatias/mstack/pull/100),
  [`42da48e`](https://github.com/justmatias/mstack/commit/42da48ece3fcce35d9b57be63cdc0d698e7d6b3a))

### Refactoring

- **platform**: Drop WSL support
  ([`8934f13`](https://github.com/justmatias/mstack/commit/8934f1352abe52ac5f0b0ef20fbbfdb26b823311))

### Breaking Changes

- **platform**: MSTACK_PLATFORM and MSTACK_WINDOWS_HOME are no longer read, doctor no longer reports
  platform/wsl-cursor, and `mstack platform --json` prints "home" instead of the "homes" map.


## v8.6.0 (2026-12-03)

### Bug Fixes

- **lint**: Report a chained body subscript only once
  ([`ecabba6`](https://github.com/justmatias/mstack/commit/ecabba62c83d16a19e65cfc01ae161bfec4a615e))

### Documentation

- **rules**: Require state assertions around state changes
  ([`8862e5d`](https://github.com/justmatias/mstack/commit/8862e5df866a42f9b9c0fd17310a3b1568608eab))

- **rules**: State the new test assertion conventions
  ([`120dd02`](https://github.com/justmatias/mstack/commit/120dd0295fcc14382943386ee1d062de862c0700))

### Features

- **rules**: Add data access guidance on repeated queries
  ([`27bd491`](https://github.com/justmatias/mstack/commit/27bd491950f38b365ee5b0098d3fcac7b7015be6))

- **rules**: Add no-bool-literal-assert check
  ([`2d2f41d`](https://github.com/justmatias/mstack/commit/2d2f41dc2722b0e23c7d590d8a22fbba40dde644))

- **rules**: Add no-json-body-indexing check
  ([`f600c2a`](https://github.com/justmatias/mstack/commit/f600c2ac99eb805f6621cabe4bb63603a70ff3f8))


## v8.5.0 (2026-12-03)

### Documentation

- **rules**: Clarify review guidance for Python and tests
  ([#95](https://github.com/justmatias/mstack/pull/95),
  [`16fe95a`](https://github.com/justmatias/mstack/commit/16fe95a562acd1f605894cfdd93a92bd2b57d87d))

- **rules**: Clarify when to use pytest fixture markers
  ([#94](https://github.com/justmatias/mstack/pull/94),
  [`defb314`](https://github.com/justmatias/mstack/commit/defb314435a142e81f4d1c6e472701e5f16bed61))

- **rules**: Pass operation-local data explicitly
  ([#95](https://github.com/justmatias/mstack/pull/95),
  [`16fe95a`](https://github.com/justmatias/mstack/commit/16fe95a562acd1f605894cfdd93a92bd2b57d87d))

- **rules**: Place helpers with their shared test callers
  ([#95](https://github.com/justmatias/mstack/pull/95),
  [`16fe95a`](https://github.com/justmatias/mstack/commit/16fe95a562acd1f605894cfdd93a92bd2b57d87d))

- **rules**: Test application serialization contracts
  ([#95](https://github.com/justmatias/mstack/pull/95),
  [`16fe95a`](https://github.com/justmatias/mstack/commit/16fe95a562acd1f605894cfdd93a92bd2b57d87d))

### Features

- **rules**: Add no-type-checking-import check
  ([`ce9d91e`](https://github.com/justmatias/mstack/commit/ce9d91eb755f46d83b25d5950d9d122448b33d8c))


## v8.4.0 (2026-12-01)

### Features

- **skills**: Enable natural-language invocation of Reflect
  ([`1602030`](https://github.com/justmatias/mstack/commit/1602030a499b8d09bd9fb0a827c826337038df51))


## v8.3.1 (2026-11-30)

### Bug Fixes

- **lint**: Migrate mstack to the Rulepack checks layout
  ([`8fec6a1`](https://github.com/justmatias/mstack/commit/8fec6a134c9e19145b984a1eebeac1d9d2f1a0c8))

- **lint**: Pin the published Rulepack v0.15.0 tag
  ([`ab101e5`](https://github.com/justmatias/mstack/commit/ab101e557fa833f814b81c7b864a1ef4cf4acb82))


## v8.3.0 (2026-11-29)

### Bug Fixes

- **lint**: Catch broad exceptions in pytest raises tuples
  ([`8fc74c0`](https://github.com/justmatias/mstack/commit/8fc74c0ca4dad6909a4e9917c24246033d0fe279))

- **lint**: Catch missing pytest skip and xfail reasons
  ([`ee7a401`](https://github.com/justmatias/mstack/commit/ee7a401144ae079a4273275ca2ea8d5648633229))

- **reflect**: Prefer standalone automated checks
  ([`4ce1589`](https://github.com/justmatias/mstack/commit/4ce158925087c1f6389b587cde1736d6200898a1))

### Documentation

- **rules**: Link existing pytest checks
  ([`f20145e`](https://github.com/justmatias/mstack/commit/f20145ea0b2ea11e64d09b53b33e34203e0aa1d4))

- **rules**: Link the model boilerplate check
  ([`51246e0`](https://github.com/justmatias/mstack/commit/51246e06c1d68b924dabbe2ad4cc873e989e2cc6))

### Features

- **lint**: Enforce Conventional Commit message format
  ([`2a1915c`](https://github.com/justmatias/mstack/commit/2a1915c932baf8631a027c9e023ada10fad1245e))

- **lint**: Fail the full scan on every rule violation
  ([`afbefce`](https://github.com/justmatias/mstack/commit/afbefceea7a0a52167121d3589ee7a6c34824582))

### Refactoring

- **lint**: Leave commit messages to commitlint
  ([`5c0ffa3`](https://github.com/justmatias/mstack/commit/5c0ffa3830500c019d29c8db1d5bae35c2598ee1))

- **rules**: Defer fixture syntax to lint checks
  ([`b4ff3d5`](https://github.com/justmatias/mstack/commit/b4ff3d50cbedf5f458c724fec9bacbec770b2642))

- **rules**: Defer import syntax to lint checks
  ([`864bd97`](https://github.com/justmatias/mstack/commit/864bd97c5a14f1a1c1b11f4f3759bac89ca5c9d8))


## v8.2.0 (2026-11-29)

### Features

- **rules**: Import sibling modules relatively
  ([`6d01cd8`](https://github.com/justmatias/mstack/commit/6d01cd8d815e58956ff9a43a2d035ac90925a2ce))


## v8.1.0 (2026-11-28)

### Bug Fixes

- **setup**: Point the principles header at the grouped sync skill
  ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))

- **skills**: Stop review-loop from assuming an attribution line
  ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))

- **skills**: Trigger declutter with /declutter
  ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))

### Documentation

- **readme**: Describe the release as prepared in the pull request
  ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))

- **specs**: Track planned work in an issue instead of docs/specs
  ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))

### Features

- **skills**: Add to-issues to move Markdown specs into GitHub issues
  ([`ee04496`](https://github.com/justmatias/mstack/commit/ee04496ebf75dc68203d0c0b550ad9318ca33edb))

### Refactoring

- Remove unused setup assets, specs and the recall skill
  ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))

- **setup**: Drop the mcp/ and instructions/ asset folders
  ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))

- **skills**: Remove the recall skill ([#85](https://github.com/justmatias/mstack/pull/85),
  [`9ba045d`](https://github.com/justmatias/mstack/commit/9ba045da834e075dc1d8f2c8cab7fa926532598a))


## v8.0.0 (2026-11-28)

### Build System

- Replace the Makefile with poethepoet tasks
  ([`0a028ba`](https://github.com/justmatias/mstack/commit/0a028baa2085d8ff12aa87c8cabe051fb87c259c))

- **make**: Drop the demo target
  ([`388c31f`](https://github.com/justmatias/mstack/commit/388c31fa84e6d7a0f0883a0f72b9d43b8046de4c))

- **make**: Drop the unused guards target and a stale comment
  ([`1b901e8`](https://github.com/justmatias/mstack/commit/1b901e88cb075adebc5c146cb1c5f0dd1e2fe85d))

### Chores

- **deps**: Bump pyyaml to 6.0.4 and types-pyyaml
  ([#82](https://github.com/justmatias/mstack/pull/82),
  [`c7e422d`](https://github.com/justmatias/mstack/commit/c7e422d9e6a72012bbf4a8e7baabd12f698d9759))

### Documentation

- **guards**: Fix the v0.7.0 migration steps for consumer repos
  ([`063ae69`](https://github.com/justmatias/mstack/commit/063ae695994c81861604e256b022f1cf9e4dd2e1))

- **guards**: Keep the CLI commands in one table
  ([`560842a`](https://github.com/justmatias/mstack/commit/560842abc87533ab362f9e19241afb9dcbb1f232))

- **guards**: Say which command runs the guards in the workflow
  ([`bd5170f`](https://github.com/justmatias/mstack/commit/bd5170fdea0f1e5511add7a8e60fde81544136b1))

### Features

- **guards**: Move four guards from rulepack into mstack
  ([`00297e9`](https://github.com/justmatias/mstack/commit/00297e918a359ccc7d04fdbc17855d6d5248a712))

### Refactoring

- **guards**: Drop .mstack.toml and read only .rulepack.toml
  ([`77a578f`](https://github.com/justmatias/mstack/commit/77a578f9fb6aaef0c851a2b1ab0e078876fb5555))

- **guards**: Drop duplicate helpers and dead branches in the port
  ([`143e226`](https://github.com/justmatias/mstack/commit/143e22665900c3964898eeb1c6cbbac57458deb8))

- **guards**: Keep only the coverage guard from rulepack
  ([`583f7bf`](https://github.com/justmatias/mstack/commit/583f7bfc06a7af5f485939ed86a6cd1244cd266a))


## v7.4.0 (2026-11-26)

### Features

- **guards**: Fail when a check in lint/ has no rule test
  ([`29f302e`](https://github.com/justmatias/mstack/commit/29f302e446884420c735f49efbc818c62405ab7c))


## v7.3.0 (2026-11-26)

### Features

- **rules**: Apply side-effect fixtures with usefixtures
  ([`4ebdcb8`](https://github.com/justmatias/mstack/commit/4ebdcb8b20bb1426970ab42a7a3823e9216b597b))


## v7.2.0 (2026-11-26)

### Features

- **rules**: Parametrize fixtures instead of tests
  ([`71113fa`](https://github.com/justmatias/mstack/commit/71113fadce369b5c86fdb94ebd2731c9a64f7d32))


## v7.1.0 (2026-11-26)

### Documentation

- Ask before locking a source, and never lock in sync --check
  ([`ac07d29`](https://github.com/justmatias/mstack/commit/ac07d29fdb837342206fca3d9f2318922f81e77e))

- Cover locking and selecting packs in sync and the migration
  ([`b9794a4`](https://github.com/justmatias/mstack/commit/b9794a403974ad569327db40d288141bb4ed0fae))

### Features

- Publish the checks as packs for rulepack
  ([`dca97fd`](https://github.com/justmatias/mstack/commit/dca97fda2ab6d00fceee7ee913d02f094cafdb8c))


## v7.0.0 (2026-11-26)

### Bug Fixes

- **doctor**: Find v6 hooks in Codex's config.toml too
  ([`07c054f`](https://github.com/justmatias/mstack/commit/07c054f569d60f304888f97c70f351efb10e2ca4))

- **doctor**: Make the rulepack and stale-hook checks reliable
  ([`22dc055`](https://github.com/justmatias/mstack/commit/22dc0552bb34c62b6b2ee9be112d0cba26ef7442))

- **doctor**: Report settings that still run mstack hook
  ([`adda1ac`](https://github.com/justmatias/mstack/commit/adda1aca31d8deb9221f37af2385879b91fcc21a))

### Chores

- Remove leftovers of the moved enforcement code
  ([`7d0f5a8`](https://github.com/justmatias/mstack/commit/7d0f5a8fcbd7fc3843b16403068b12e8b3463680))

### Documentation

- **specs**: Hand all enforcement to rulepack in one cutover
  ([#74](https://github.com/justmatias/mstack/pull/74),
  [`cd1dddb`](https://github.com/justmatias/mstack/commit/cd1dddb7c85707c488a75717b5c4622536540abd))

- **specs**: Plan handing all enforcement to rulepack
  ([#74](https://github.com/justmatias/mstack/pull/74),
  [`cd1dddb`](https://github.com/justmatias/mstack/commit/cd1dddb7c85707c488a75717b5c4622536540abd))

- **specs**: Plan moving the linter into rulepack
  ([#74](https://github.com/justmatias/mstack/pull/74),
  [`cd1dddb`](https://github.com/justmatias/mstack/commit/cd1dddb7c85707c488a75717b5c4622536540abd))

- **specs**: Remove the shipped shared-rule-packs spec
  ([#74](https://github.com/justmatias/mstack/pull/74),
  [`cd1dddb`](https://github.com/justmatias/mstack/commit/cd1dddb7c85707c488a75717b5c4622536540abd))

### Features

- Hand all enforcement to rulepack
  ([`5d505c3`](https://github.com/justmatias/mstack/commit/5d505c37f3b6148527323f1ccf31874e1e5f3e7f))

### Testing

- Scan readmes, hooks and CI for moved mstack commands
  ([`9e56ad3`](https://github.com/justmatias/mstack/commit/9e56ad339099524c35827d6aec5d72e3a668bbec))

### Breaking Changes

- Mstack lint, coverage, domain-check, exceptions, commit-msg, hook, init, config and packs are
  gone, along with action.yml, .pre-commit-hooks.yaml and the bundled packs. Use rulepack; repos
  that select packs stay on mstack v6.x.


## v6.7.1 (2026-11-24)

### Bug Fixes

- **cleanup**: Scan rule backups beside the checkout's rules folder
  ([`4b387ae`](https://github.com/justmatias/mstack/commit/4b387ae2ce53706d72926c03cb32a1be97050ffb))

- **skills**: Back up rules beside the rules folder, not inside it
  ([`62c5b40`](https://github.com/justmatias/mstack/commit/62c5b404e4aec9ef18dce888074c70b3c1e7bdff))

### Refactoring

- **tests**: Give cleanup tests their own package
  ([`4174b4e`](https://github.com/justmatias/mstack/commit/4174b4edb4f86b7380406fd582d09b0bce0e70fa))


## v6.7.0 (2026-11-24)

### Bug Fixes

- **rules**: Credit the skill's own Apache-2.0 license
  ([`c6450e8`](https://github.com/justmatias/mstack/commit/c6450e863e53a9b9498810bdd02d5cb988def7d7))

### Features

- **rules**: Name branches type/short-description
  ([`91bd250`](https://github.com/justmatias/mstack/commit/91bd250f16e2e4600113ce389a4accc8920038fa))


## v6.6.0 (2026-11-24)

### Features

- **rules**: Name compound keyword conditions
  ([`a2f86fa`](https://github.com/justmatias/mstack/commit/a2f86fa38a6e589c47ebb0094a535ec1358ba04c))

- **rules**: Prefer named fields for structured returns
  ([`89fbc69`](https://github.com/justmatias/mstack/commit/89fbc69de0bda79083f3bee024da4ab5a13474ff))


## v6.5.0 (2026-11-24)

### Bug Fixes

- **skills**: Close stdin when running a reviewer CLI
  ([#70](https://github.com/justmatias/mstack/pull/70),
  [`7f701b1`](https://github.com/justmatias/mstack/commit/7f701b1b93b12571ea0960993c2ba524a281ec59))

- **skills**: Close stdin when running a reviewer CLI
  ([#68](https://github.com/justmatias/mstack/pull/68),
  [`362ed27`](https://github.com/justmatias/mstack/commit/362ed274159fc08d063cb6efd219963e065ac0ec))

### Features

- **rules**: Add conftest-has-only-fixtures check
  ([#70](https://github.com/justmatias/mstack/pull/70),
  [`7f701b1`](https://github.com/justmatias/mstack/commit/7f701b1b93b12571ea0960993c2ba524a281ec59))

- **rules**: Add conftest-has-only-fixtures check
  ([#68](https://github.com/justmatias/mstack/pull/68),
  [`362ed27`](https://github.com/justmatias/mstack/commit/362ed274159fc08d063cb6efd219963e065ac0ec))

- **rules**: Clarify naming for result models ([#70](https://github.com/justmatias/mstack/pull/70),
  [`7f701b1`](https://github.com/justmatias/mstack/commit/7f701b1b93b12571ea0960993c2ba524a281ec59))

- **rules**: Name functions with a verb phrase
  ([`4135aa5`](https://github.com/justmatias/mstack/commit/4135aa5e47f91f912392af38b61083dcddb3395c))


## v6.4.0 (2026-11-23)

### Bug Fixes

- **skills**: Close stdin when running a reviewer CLI
  ([`7dd0027`](https://github.com/justmatias/mstack/commit/7dd002720dc12741add7e0bbddb0123a61c87c13))

### Features

- **rules**: Add conftest-has-only-fixtures check
  ([`7d94462`](https://github.com/justmatias/mstack/commit/7d944622e3424621e218c8f540d1373fffb9f336))


## v6.3.0 (2026-11-23)

### Bug Fixes

- **testing**: Align the valid fixture with the test-name rule
  ([`ceadc39`](https://github.com/justmatias/mstack/commit/ceadc3986088f1984f3e83850aec160e906d529e))

### Features

- **testing**: Check descriptive test names
  ([`d020c74`](https://github.com/justmatias/mstack/commit/d020c7427f9503cb8fa0f7dbdc584f5345f1fcea))


## v6.2.0 (2026-11-23)

### Features

- **reflect**: Open PRs for approved mstack contributions
  ([`412c3ae`](https://github.com/justmatias/mstack/commit/412c3aee710387963c980b71bae72522de9a359b))

- **rules**: Clarify which pytest setup belongs in fixtures
  ([`88bc095`](https://github.com/justmatias/mstack/commit/88bc0956fa8be838970bdf1d43287f240daaaf2f))

- **rules**: Keep class-specific Python helpers on the class
  ([`5d17060`](https://github.com/justmatias/mstack/commit/5d170603f4ec6322067e25441fd5d677aa0f8c4d))


## v6.1.0 (2026-11-23)

### Features

- **hooks**: Run checks while agents edit
  ([`8598e74`](https://github.com/justmatias/mstack/commit/8598e743e1655343876fd42f466ed6c55b5b208a))

- **hooks**: Support Codex edit and stop hooks
  ([`052fc9a`](https://github.com/justmatias/mstack/commit/052fc9aed984f851590215cc9e2952524a2b7e68))


## v6.0.0 (2026-11-23)

### Features

- **skills**: Namespace the two-axis review command
  ([`ff95293`](https://github.com/justmatias/mstack/commit/ff952931953f5e3d2ca88855be70d0fdcc136e38))

- **skills**: Rename review command to diff-review
  ([`242e3ea`](https://github.com/justmatias/mstack/commit/242e3ea79964e3f72bba7f8c86e2ca267c23cffc))

- **skills**: Verify sources and challenge decisions earlier
  ([`e007505`](https://github.com/justmatias/mstack/commit/e007505be08f8bfb7c9479cb031c571ed5d4f0a4))


## v5.7.0 (2026-11-22)

### Features

- **rules**: Add sleep, raises and skip guidance to testing
  ([`3f26c1e`](https://github.com/justmatias/mstack/commit/3f26c1e3f75a23a31222c5d5a881b8b438927976))

- **rules**: Expand commit format and branch guidance
  ([`6e86513`](https://github.com/justmatias/mstack/commit/6e86513d2493c30aff6e6a03da42623dd1301ae3))


## v5.6.0 (2026-11-22)

### Documentation

- Consolidate optional agent asset guides ([#61](https://github.com/justmatias/mstack/pull/61),
  [`fafaf42`](https://github.com/justmatias/mstack/commit/fafaf42a5479b4bf79fe39bf7db1401e05eaa314))

### Features

- **reflect**: Offer shared rules and checks as mstack contributions
  ([`9f65363`](https://github.com/justmatias/mstack/commit/9f65363b685bdeec6f72b694d3f2804400b0eb58))

### Testing

- Allow absent optional asset folders ([#61](https://github.com/justmatias/mstack/pull/61),
  [`fafaf42`](https://github.com/justmatias/mstack/commit/fafaf42a5479b4bf79fe39bf7db1401e05eaa314))


## v5.5.0 (2026-11-22)

### Bug Fixes

- **lint**: Isolate shared pack scans and CI settings
  ([`690fb9d`](https://github.com/justmatias/mstack/commit/690fb9d068ff735a47099d016823cdbbf0fb611f))

### Continuous Integration

- Run checks on the automation update
  ([`4737c54`](https://github.com/justmatias/mstack/commit/4737c541e96d4967a7f4474fa320c5f57db6f12c))

### Features

- **lint**: Ship shared rule packs with mstack
  ([`eac2ec1`](https://github.com/justmatias/mstack/commit/eac2ec1f42ca96083e65e38a43323dd1c9b52698))


## v5.4.0 (2026-11-21)

### Bug Fixes

- **rules**: Match Python lint cases more precisely
  ([`aa649bb`](https://github.com/justmatias/mstack/commit/aa649bbb46b56028e03f59521cfe695e9c76bb16))

### Features

- **rules**: Add engineering principles adapted from pstack
  ([`a21daf0`](https://github.com/justmatias/mstack/commit/a21daf0da37d12ba92e35c7e9016a63676ac774a))

- **rules**: Add module, fixture, MCP, logging and pin rules with checks
  ([`cecc084`](https://github.com/justmatias/mstack/commit/cecc084a88286b10d5395d37695aa17b73492f2f))

- **rules**: Let shared checks stand without prose
  ([`b2a2dd7`](https://github.com/justmatias/mstack/commit/b2a2dd796a8b0b5eae8c9b9a4b0baf0300eba627))

### Refactoring

- **rules**: Drop the logging and MCP server rules
  ([`dbab6b8`](https://github.com/justmatias/mstack/commit/dbab6b86ff6ada597695cdfc675c44641e3c0541))

### Testing

- **render**: Move the expected-rendering helper into a conftest fixture
  ([`2c1510d`](https://github.com/justmatias/mstack/commit/2c1510df9d13c2b12998904352362b9880147564))


## v5.3.0 (2026-11-21)

### Features

- **cleanup**: Prune old mstack backups
  ([`1fd4c5f`](https://github.com/justmatias/mstack/commit/1fd4c5f7c8662617950aadf9fafdd77837342fea))


## v5.2.0 (2026-11-21)

### Features

- **skills**: Add five skills adapted from pstack
  ([`8f739b0`](https://github.com/justmatias/mstack/commit/8f739b0da3fa8b38dadf7666fe8d78859481b07f))

- **skills**: Delete the merged branch at the end of full-send
  ([`3c083ca`](https://github.com/justmatias/mstack/commit/3c083ca555ac9515193622d6c93b0ff9b5af6199))


## v5.1.1 (2026-11-21)

### Bug Fixes

- **ci**: Keep the bump-level regexes in variables
  ([#53](https://github.com/justmatias/mstack/pull/53),
  [`2540dd5`](https://github.com/justmatias/mstack/commit/2540dd54d77501e7317ff1aebadf22f8aa93987f))

- **ci**: Make the release-prepare bump commit and re-run cleanly
  ([`347bcea`](https://github.com/justmatias/mstack/commit/347bceaac47a30f00362e4f3897674e2ff7432ae))

- **ci**: Quote the bump level values for shellcheck
  ([#53](https://github.com/justmatias/mstack/pull/53),
  [`2540dd5`](https://github.com/justmatias/mstack/commit/2540dd54d77501e7317ff1aebadf22f8aa93987f))

- **skills**: Remove stale top-level copies of shipping skills
  ([#49](https://github.com/justmatias/mstack/pull/49),
  [`5a9037a`](https://github.com/justmatias/mstack/commit/5a9037afae89defd39d2300d027a3b2f78dc3c65))

### Continuous Integration

- **release**: Bump the version inside the PR instead of pushing to main
  ([#53](https://github.com/justmatias/mstack/pull/53),
  [`2540dd5`](https://github.com/justmatias/mstack/commit/2540dd54d77501e7317ff1aebadf22f8aa93987f))

- **release**: Bump the version inside the PR so main never needs a push
  ([#53](https://github.com/justmatias/mstack/pull/53),
  [`2540dd5`](https://github.com/justmatias/mstack/commit/2540dd54d77501e7317ff1aebadf22f8aa93987f))

- **release**: Update the pinned mstack revision in the README on each release
  ([#52](https://github.com/justmatias/mstack/pull/52),
  [`d10003d`](https://github.com/justmatias/mstack/commit/d10003ddade6c978836907b9060ed0b981ea2244))

### Documentation

- **skills**: Pin reflect and correct to the upstream pstack commit
  ([#48](https://github.com/justmatias/mstack/pull/48),
  [`d640c98`](https://github.com/justmatias/mstack/commit/d640c98afcb754703abd28fe48465b70b46204b6))

- **specs**: Drop specs the agent-driven setup made moot
  ([#54](https://github.com/justmatias/mstack/pull/54),
  [`489ec5f`](https://github.com/justmatias/mstack/commit/489ec5fd1edd20111084455227e9e61da9e33e89))

### Features

- **skills**: Add full-send, full-stop, babysit-pr and review-loop
  ([#47](https://github.com/justmatias/mstack/pull/47),
  [`93a366a`](https://github.com/justmatias/mstack/commit/93a366a72684628c5f38adae07a423abe18de192))

- **skills**: Add full-send, full-stop, babysit-pr and review-loop
  ([#45](https://github.com/justmatias/mstack/pull/45),
  [`f6a8ddd`](https://github.com/justmatias/mstack/commit/f6a8dddb9f5097932266b28ef0d0ece94a9029d5))

- **skills**: Add grill-me, handoff and research from mattpocock/skills
  ([#50](https://github.com/justmatias/mstack/pull/50),
  [`86513b5`](https://github.com/justmatias/mstack/commit/86513b590d4036537b5412752d6c7dd377f961a9))

- **skills**: Add implement cadence and declutter step to full-send
  ([#47](https://github.com/justmatias/mstack/pull/47),
  [`93a366a`](https://github.com/justmatias/mstack/commit/93a366a72684628c5f38adae07a423abe18de192))

- **skills**: Add implement cadence and declutter step to full-send
  ([#45](https://github.com/justmatias/mstack/pull/45),
  [`f6a8ddd`](https://github.com/justmatias/mstack/commit/f6a8dddb9f5097932266b28ef0d0ece94a9029d5))

- **skills**: Add show-me skill adapted from humanlayer/skills
  ([#49](https://github.com/justmatias/mstack/pull/49),
  [`5a9037a`](https://github.com/justmatias/mstack/commit/5a9037afae89defd39d2300d027a3b2f78dc3c65))

### Refactoring

- **skills**: Group skills by topic ([#47](https://github.com/justmatias/mstack/pull/47),
  [`93a366a`](https://github.com/justmatias/mstack/commit/93a366a72684628c5f38adae07a423abe18de192))

- **skills**: Rename open-pull-request to open-pr
  ([#51](https://github.com/justmatias/mstack/pull/51),
  [`962d65c`](https://github.com/justmatias/mstack/commit/962d65c118b946b6f7e57eaa4a57739576934acd))

- **skills**: Trim duplicated text from four skills
  ([#51](https://github.com/justmatias/mstack/pull/51),
  [`962d65c`](https://github.com/justmatias/mstack/commit/962d65c118b946b6f7e57eaa4a57739576934acd))

- **skills**: Trim duplicated text from integrate, declutter, show-me and open-pull-request
  ([#51](https://github.com/justmatias/mstack/pull/51),
  [`962d65c`](https://github.com/justmatias/mstack/commit/962d65c118b946b6f7e57eaa4a57739576934acd))


## v5.1.0 (2026-11-20)

### Documentation

- List the pstack skills and their overlaps ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

### Features

- **agents**: Add comment-sicko and the no-comments skill
  ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **rules**: Forbid AI attribution in commits and PRs
  ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **skills**: Add bro ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **skills**: Add how and why ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **skills**: Add leave-pr-comments ([#42](https://github.com/justmatias/mstack/pull/42),
  [`b6ff6ed`](https://github.com/justmatias/mstack/commit/b6ff6ed3c66f06caec55f5cc7a3a5c05ffcb7777))

- **skills**: Add modernize ([#42](https://github.com/justmatias/mstack/pull/42),
  [`b6ff6ed`](https://github.com/justmatias/mstack/commit/b6ff6ed3c66f06caec55f5cc7a3a5c05ffcb7777))

- **skills**: Add open-pull-request ([#42](https://github.com/justmatias/mstack/pull/42),
  [`b6ff6ed`](https://github.com/justmatias/mstack/commit/b6ff6ed3c66f06caec55f5cc7a3a5c05ffcb7777))

- **skills**: Add open-pull-request, leave-pr-comments and modernize
  ([#42](https://github.com/justmatias/mstack/pull/42),
  [`b6ff6ed`](https://github.com/justmatias/mstack/commit/b6ff6ed3c66f06caec55f5cc7a3a5c05ffcb7777))

- **skills**: Add pstack skills and the comment-sicko agent
  ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **skills**: Add recall ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **skills**: Add sharpen ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **skills**: Add teach ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

- **skills**: Add unslop ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))

### Refactoring

- **skills**: Rename code-simplification to declutter
  ([#43](https://github.com/justmatias/mstack/pull/43),
  [`cff5a87`](https://github.com/justmatias/mstack/commit/cff5a8755a0c693000411ecc3f895688d0c0786c))


## v5.0.0 (2026-11-20)

### Documentation

- **specs**: Plan a shared ~/.agents/skills copy in more-agent-tools
  ([#40](https://github.com/justmatias/mstack/pull/40),
  [`a25eeb7`](https://github.com/justmatias/mstack/commit/a25eeb77a606f0f728c1707f000c5afd1f3179fa))

### Features

- **doctor**: Add the repair skill and point doctor's fixes at it
  ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))

- **setup**: Let the agent drive setup, and drop the manifest
  ([#40](https://github.com/justmatias/mstack/pull/40),
  [`a25eeb7`](https://github.com/justmatias/mstack/commit/a25eeb77a606f0f728c1707f000c5afd1f3179fa))

- **setup**: Load the setup skill from .agents/skills for every agent
  ([#40](https://github.com/justmatias/mstack/pull/40),
  [`a25eeb7`](https://github.com/justmatias/mstack/commit/a25eeb77a606f0f728c1707f000c5afd1f3179fa))

- **skills**: Add code-simplification from addyosmani/agent-skills
  ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))

- **skills**: Add review, code-simplification and repair
  ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))

- **skills**: Add the review skill ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))


## v4.2.0 (2026-11-20)

### Features

- **doctor**: Add the repair skill and point doctor's fixes at it
  ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))

- **skills**: Add code-simplification from addyosmani/agent-skills
  ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))

- **skills**: Add review, code-simplification and repair
  ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))

- **skills**: Add the review skill ([#39](https://github.com/justmatias/mstack/pull/39),
  [`783e67e`](https://github.com/justmatias/mstack/commit/783e67e057d9dc51f1fbad44d6c6dc0d45b3ec54))


## v4.1.0 (2026-11-20)

### Features

- **skills**: Decide between a static check and llm-review
  ([#38](https://github.com/justmatias/mstack/pull/38),
  [`b81b704`](https://github.com/justmatias/mstack/commit/b81b70481b48dabeb1b0bc73c7c4c30ac7414132))


## v4.0.0 (2026-11-20)

### Features

- **integrate**: Integrate rules from GitHub, not only skills
  ([#37](https://github.com/justmatias/mstack/pull/37),
  [`e2a3120`](https://github.com/justmatias/mstack/commit/e2a31201e7d3a62562e491a4e2af2601f53b882b))

- **skills**: Integrate rules, and shorten the skill names
  ([#37](https://github.com/justmatias/mstack/pull/37),
  [`e2a3120`](https://github.com/justmatias/mstack/commit/e2a31201e7d3a62562e491a4e2af2601f53b882b))

- **skills**: Shorten the skill names ([#37](https://github.com/justmatias/mstack/pull/37),
  [`e2a3120`](https://github.com/justmatias/mstack/commit/e2a31201e7d3a62562e491a4e2af2601f53b882b))


## v3.13.0 (2026-11-20)

### Features

- **platform**: Behave the same on Linux, macOS, Windows and WSL
  ([#31](https://github.com/justmatias/mstack/pull/31),
  [`4c846e4`](https://github.com/justmatias/mstack/commit/4c846e438e328b5012a436886c5567a8d42b4d06))


## v3.12.0 (2026-11-20)

### Features

- **doctor**: Verify a machine's setup with mstack doctor
  ([#30](https://github.com/justmatias/mstack/pull/30),
  [`1c38399`](https://github.com/justmatias/mstack/commit/1c3839956dc3c5c3e3ea3e69a8c8d26372773e0a))


## v3.11.0 (2026-11-20)

### Features

- **init**: Scaffold the rules-as-checks layout with mstack init
  ([#29](https://github.com/justmatias/mstack/pull/29),
  [`4e400cc`](https://github.com/justmatias/mstack/commit/4e400cc3939396d379ab256a1b5ff6681141205b))


## v3.10.0 (2026-11-20)

### Features

- **ci**: Add a reusable GitHub Action that runs mstack lint
  ([#28](https://github.com/justmatias/mstack/pull/28),
  [`ef8c991`](https://github.com/justmatias/mstack/commit/ef8c99132afedf96f2ab08b7c55b89e3c627cc66))


## v3.9.0 (2026-11-20)

### Features

- **hooks**: Publish the checks as pre-commit hooks for other repos
  ([#27](https://github.com/justmatias/mstack/pull/27),
  [`887650d`](https://github.com/justmatias/mstack/commit/887650dd7f80ade5d4d13dac64d278f0c52a0b4c))


## v3.8.0 (2026-11-20)

### Features

- **rules**: Add test-code rules and checks ([#34](https://github.com/justmatias/mstack/pull/34),
  [`bda9b66`](https://github.com/justmatias/mstack/commit/bda9b66b017c3ea90068cd9ade306bbd6cdc13a6))


## v3.7.0 (2026-11-20)

### Bug Fixes

- **platform**: Portable config paths and test homes on Windows
  ([#35](https://github.com/justmatias/mstack/pull/35),
  [`adee83e`](https://github.com/justmatias/mstack/commit/adee83e95360551bc247d50344bb16fdc04b0f9f))

### Documentation

- **commit-msg**: Document the command and [commits] in the README
  ([#35](https://github.com/justmatias/mstack/pull/35),
  [`adee83e`](https://github.com/justmatias/mstack/commit/adee83e95360551bc247d50344bb16fdc04b0f9f))

### Features

- **coverage**: Let a rule be enforced by a pre-commit hook
  ([#35](https://github.com/justmatias/mstack/pull/35),
  [`adee83e`](https://github.com/justmatias/mstack/commit/adee83e95360551bc247d50344bb16fdc04b0f9f))

- **rules**: Add git commit rules and mstack commit-msg
  ([#35](https://github.com/justmatias/mstack/pull/35),
  [`adee83e`](https://github.com/justmatias/mstack/commit/adee83e95360551bc247d50344bb16fdc04b0f9f))


## v3.6.0 (2026-11-20)

### Bug Fixes

- **platform**: Portable config paths and test homes on Windows
  ([#33](https://github.com/justmatias/mstack/pull/33),
  [`9f4f831`](https://github.com/justmatias/mstack/commit/9f4f83126d24cc5a9733d0c8932bdae862515307))

### Features

- **coverage**: Let a rule be enforced by a pre-commit hook
  ([#33](https://github.com/justmatias/mstack/pull/33),
  [`9f4f831`](https://github.com/justmatias/mstack/commit/9f4f83126d24cc5a9733d0c8932bdae862515307))

- **rules**: Add shell script rules and checks ([#33](https://github.com/justmatias/mstack/pull/33),
  [`9f4f831`](https://github.com/justmatias/mstack/commit/9f4f83126d24cc5a9733d0c8932bdae862515307))

### Testing

- **lint**: Copy the pre-commit config into the lint sandbox
  ([#33](https://github.com/justmatias/mstack/pull/33),
  [`9f4f831`](https://github.com/justmatias/mstack/commit/9f4f83126d24cc5a9733d0c8932bdae862515307))

- **lint**: Name the scanned sample so leak-check ignores the rules' prose
  ([#33](https://github.com/justmatias/mstack/pull/33),
  [`9f4f831`](https://github.com/justmatias/mstack/commit/9f4f83126d24cc5a9733d0c8932bdae862515307))


## v3.5.0 (2026-11-20)

### Bug Fixes

- **coverage**: Ignore malformed entries in the pre-commit config
  ([#32](https://github.com/justmatias/mstack/pull/32),
  [`9ec992d`](https://github.com/justmatias/mstack/commit/9ec992d7f247b92102ea46fc6391e0cff62e20b1))

- **platform**: Portable config paths and test homes on Windows
  ([#32](https://github.com/justmatias/mstack/pull/32),
  [`9ec992d`](https://github.com/justmatias/mstack/commit/9ec992d7f247b92102ea46fc6391e0cff62e20b1))

### Features

- **coverage**: Let a rule be enforced by a pre-commit hook
  ([#32](https://github.com/justmatias/mstack/pull/32),
  [`9ec992d`](https://github.com/justmatias/mstack/commit/9ec992d7f247b92102ea46fc6391e0cff62e20b1))


## v3.4.0 (2026-11-20)

### Features

- **lint**: Ship ast-grep and import-linter with the CLI and add mstack lint
  ([#26](https://github.com/justmatias/mstack/pull/26),
  [`64f6b14`](https://github.com/justmatias/mstack/commit/64f6b142849c0f42fb010b8b8434d6b82f3464bc))


## v3.3.0 (2026-11-20)

### Features

- **guards**: Add mstack skills-check to validate skills
  ([#24](https://github.com/justmatias/mstack/pull/24),
  [`1b016e7`](https://github.com/justmatias/mstack/commit/1b016e77dcf8e5c23f45992e76f4befeff6051f8))


## v3.2.0 (2026-11-20)

### Documentation

- **setup-mstack**: Reword which items step 5 asks about
  ([#23](https://github.com/justmatias/mstack/pull/23),
  [`378b672`](https://github.com/justmatias/mstack/commit/378b6723f0f233eebb6c1fb7554cc0894c0e318c))

### Features

- **install**: Add agents, MCP servers, instructions and settings folders
  ([#23](https://github.com/justmatias/mstack/pull/23),
  [`378b672`](https://github.com/justmatias/mstack/commit/378b6723f0f233eebb6c1fb7554cc0894c0e318c))

- **install**: Record installed items in a manifest
  ([#23](https://github.com/justmatias/mstack/pull/23),
  [`378b672`](https://github.com/justmatias/mstack/commit/378b6723f0f233eebb6c1fb7554cc0894c0e318c))


## v3.1.0 (2026-11-20)

### Continuous Integration

- Audit the locked dependencies, least-privilege permissions and drop redundant steps
  ([#18](https://github.com/justmatias/mstack/pull/18),
  [`e42e9d5`](https://github.com/justmatias/mstack/commit/e42e9d50c889bbb3ee44f0a27088f09d59754d03))

### Documentation

- Simplify the README and add a getting started section
  ([#19](https://github.com/justmatias/mstack/pull/19),
  [`dd55a73`](https://github.com/justmatias/mstack/commit/dd55a73d138f2d0355ebfeaf9e9a8a751398cdc2))

- **setup-mstack**: Reword which items step 5 asks about
  ([#22](https://github.com/justmatias/mstack/pull/22),
  [`3c28eed`](https://github.com/justmatias/mstack/commit/3c28eed8d0423930fbcc7265b57050dfff343618))

- **specs**: Add implementation plans for the cross-machine stack
  ([#20](https://github.com/justmatias/mstack/pull/20),
  [`05230f5`](https://github.com/justmatias/mstack/commit/05230f5f4c966d1493c890c020960409389febf3))

### Features

- **config**: Read repo paths from .mstack.toml
  ([#21](https://github.com/justmatias/mstack/pull/21),
  [`09dde71`](https://github.com/justmatias/mstack/commit/09dde7109a46dd761636d455e2c7d5a5915e7bc6))

- **install**: Record installed items in a manifest
  ([#22](https://github.com/justmatias/mstack/pull/22),
  [`3c28eed`](https://github.com/justmatias/mstack/commit/3c28eed8d0423930fbcc7265b57050dfff343618))


## v3.0.0 (2026-11-20)

### Features

- **integrate-skills**: Add skill to integrate skills from a GitHub URL
  ([#17](https://github.com/justmatias/mstack/pull/17),
  [`6260b0d`](https://github.com/justmatias/mstack/commit/6260b0d849d559a262710cdef27945187d0f5708))

- **integrate-skills**: Compare with every existing skill before adding a new one
  ([#17](https://github.com/justmatias/mstack/pull/17),
  [`6260b0d`](https://github.com/justmatias/mstack/commit/6260b0d849d559a262710cdef27945187d0f5708))

### Testing

- Remove the skill tests ([#17](https://github.com/justmatias/mstack/pull/17),
  [`6260b0d`](https://github.com/justmatias/mstack/commit/6260b0d849d559a262710cdef27945187d0f5708))


## v2.0.0 (2026-11-20)

### Documentation

- Record the setup-mstack end-to-end run ([#15](https://github.com/justmatias/mstack/pull/15),
  [`a3fcde1`](https://github.com/justmatias/mstack/commit/a3fcde14241329b2292222c5a0e83ccf07838497))

- **setup-mstack**: Summarize each item's purpose before asking
  ([#15](https://github.com/justmatias/mstack/pull/15),
  [`a3fcde1`](https://github.com/justmatias/mstack/commit/a3fcde14241329b2292222c5a0e83ccf07838497))

### Features

- Add setup-mstack skill that installs the skills by copy
  ([#15](https://github.com/justmatias/mstack/pull/15),
  [`a3fcde1`](https://github.com/justmatias/mstack/commit/a3fcde14241329b2292222c5a0e83ccf07838497))

### Refactoring

- Make setup a skill-only workflow and drop hooks and user-level rules
  ([#15](https://github.com/justmatias/mstack/pull/15),
  [`a3fcde1`](https://github.com/justmatias/mstack/commit/a3fcde14241329b2292222c5a0e83ccf07838497))

- Move setup-mstack into skills/ ([#15](https://github.com/justmatias/mstack/pull/15),
  [`a3fcde1`](https://github.com/justmatias/mstack/commit/a3fcde14241329b2292222c5a0e83ccf07838497))

### Testing

- Drop third-party notices file and its tests ([#15](https://github.com/justmatias/mstack/pull/15),
  [`a3fcde1`](https://github.com/justmatias/mstack/commit/a3fcde14241329b2292222c5a0e83ccf07838497))


## v1.9.0 (2026-11-19)

### Documentation

- **skills**: Credit pstack in skill frontmatter instead of a notices file
  ([#13](https://github.com/justmatias/mstack/pull/13),
  [`550bd2a`](https://github.com/justmatias/mstack/commit/550bd2ab64f0c1661ea3b6615b51f01f1cf4667c))

### Features

- **reflect-rules**: Rebase on current upstream reflect, add --deep mode
  ([#13](https://github.com/justmatias/mstack/pull/13),
  [`550bd2a`](https://github.com/justmatias/mstack/commit/550bd2ab64f0c1661ea3b6615b51f01f1cf4667c))


## v1.8.0 (2026-11-19)

### Features

- Ship the guards as an mstack CLI and fix design review findings
  ([#12](https://github.com/justmatias/mstack/pull/12),
  [`8f724ca`](https://github.com/justmatias/mstack/commit/8f724ca765db4ea1b1c9291ba867ca883b99a021))

### Refactoring

- Remove the conventions store integration ([#14](https://github.com/justmatias/mstack/pull/14),
  [`79b5ec8`](https://github.com/justmatias/mstack/commit/79b5ec8ad936c0837da759f5a4711f10cff50d36))


## v1.7.0 (2026-11-19)

### Continuous Integration

- Add pre-commit hook and GitHub Actions workflow running the single command
  ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))

### Documentation

- Record end-to-end scenario results ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))

### Features

- Add agent hooks and a configurable setup CLI ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))

- Add ast-grep checks, rule tests and import-linter contract
  ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))

- Add coverage, exception and domain-leak guards and the single command
  ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))

- Add example app, demo violations and prose rules
  ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))

- Add personal user-level rules, global hooks and conventions inventory
  ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))

- Add sync-rules, reflect-rules and correct-rules skills
  ([#11](https://github.com/justmatias/mstack/pull/11),
  [`09185c1`](https://github.com/justmatias/mstack/commit/09185c1aee2ea824aeefa47a8fa36780ef3bc2c1))


## v1.6.0 (2026-11-19)

### Bug Fixes

- Drop shebang from conventions_inventory, which runs as a module
  ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))

### Continuous Integration

- Add pre-commit hook and GitHub Actions workflow running the single command
  ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))

### Features

- Add agent hooks and a configurable setup CLI ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))

- Add ast-grep checks, rule tests and import-linter contract
  ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))

- Add coverage, exception and domain-leak guards and the single command
  ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))

- Add example app, demo violations and prose rules
  ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))

- Add personal user-level rules, global hooks and conventions inventory
  ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))

- Add sync-rules, reflect-rules and correct-rules skills
  ([#10](https://github.com/justmatias/mstack/pull/10),
  [`a415fd8`](https://github.com/justmatias/mstack/commit/a415fd89fc44bf8f3c919ccb3a24fece846a4dcf))


## v1.5.0 (2026-11-19)

### Continuous Integration

- Add pre-commit hook and GitHub Actions workflow running the single command
  ([#8](https://github.com/justmatias/mstack/pull/8),
  [`7ee0679`](https://github.com/justmatias/mstack/commit/7ee067982351b83142cac2084891c44c5b7a819a))

### Features

- Add agent hooks and a configurable setup CLI ([#8](https://github.com/justmatias/mstack/pull/8),
  [`7ee0679`](https://github.com/justmatias/mstack/commit/7ee067982351b83142cac2084891c44c5b7a819a))

- Add ast-grep checks, rule tests and import-linter contract
  ([#8](https://github.com/justmatias/mstack/pull/8),
  [`7ee0679`](https://github.com/justmatias/mstack/commit/7ee067982351b83142cac2084891c44c5b7a819a))

- Add coverage, exception and domain-leak guards and the single command
  ([#8](https://github.com/justmatias/mstack/pull/8),
  [`7ee0679`](https://github.com/justmatias/mstack/commit/7ee067982351b83142cac2084891c44c5b7a819a))

- Add example app, demo violations and prose rules
  ([#8](https://github.com/justmatias/mstack/pull/8),
  [`7ee0679`](https://github.com/justmatias/mstack/commit/7ee067982351b83142cac2084891c44c5b7a819a))


## v1.4.0 (2026-11-19)

### Continuous Integration

- Add pre-commit hook and GitHub Actions workflow running the single command
  ([#7](https://github.com/justmatias/mstack/pull/7),
  [`ac66a51`](https://github.com/justmatias/mstack/commit/ac66a51573555efbf09a3255314316edc8d0c10a))

- Run the coverage guard as a module after the scripts regrouping
  ([#7](https://github.com/justmatias/mstack/pull/7),
  [`ac66a51`](https://github.com/justmatias/mstack/commit/ac66a51573555efbf09a3255314316edc8d0c10a))

- Run the rule scan, demo and tests in ci.yml instead of a separate workflow
  ([#7](https://github.com/justmatias/mstack/pull/7),
  [`ac66a51`](https://github.com/justmatias/mstack/commit/ac66a51573555efbf09a3255314316edc8d0c10a))

### Features

- Add ast-grep checks, rule tests and import-linter contract
  ([#7](https://github.com/justmatias/mstack/pull/7),
  [`ac66a51`](https://github.com/justmatias/mstack/commit/ac66a51573555efbf09a3255314316edc8d0c10a))

- Add coverage, exception and domain-leak guards and the single command
  ([#7](https://github.com/justmatias/mstack/pull/7),
  [`ac66a51`](https://github.com/justmatias/mstack/commit/ac66a51573555efbf09a3255314316edc8d0c10a))

- Add example app, demo violations and prose rules
  ([#7](https://github.com/justmatias/mstack/pull/7),
  [`ac66a51`](https://github.com/justmatias/mstack/commit/ac66a51573555efbf09a3255314316edc8d0c10a))


## v1.3.0 (2026-11-19)

### Bug Fixes

- Drop shebangs from the Python tools now run as modules
  ([#5](https://github.com/justmatias/mstack/pull/5),
  [`509e3f5`](https://github.com/justmatias/mstack/commit/509e3f5b899be0c7b353fd7e5d665e597a060dd5))

### Features

- Add coverage, exception and domain-leak guards and the single command
  ([#5](https://github.com/justmatias/mstack/pull/5),
  [`509e3f5`](https://github.com/justmatias/mstack/commit/509e3f5b899be0c7b353fd7e5d665e597a060dd5))

### Refactoring

- Group scripts by purpose and document each one ([#5](https://github.com/justmatias/mstack/pull/5),
  [`509e3f5`](https://github.com/justmatias/mstack/commit/509e3f5b899be0c7b353fd7e5d665e597a060dd5))


## v1.2.0 (2026-11-19)

### Features

- Add ast-grep checks, rule tests and import-linter contract
  ([#4](https://github.com/justmatias/mstack/pull/4),
  [`c0dc23e`](https://github.com/justmatias/mstack/commit/c0dc23ef601d193a178a58a698757b21f3b3ef8d))


## v1.1.0 (2026-11-19)

### Bug Fixes

- Allow dataclasses when required in python-models rule
  ([#3](https://github.com/justmatias/mstack/pull/3),
  [`a3db40a`](https://github.com/justmatias/mstack/commit/a3db40aee80864abc3b9f69c9ff117e25e4d72da))

### Features

- Add example app, demo violations and prose rules
  ([#3](https://github.com/justmatias/mstack/pull/3),
  [`a3db40a`](https://github.com/justmatias/mstack/commit/a3db40aee80864abc3b9f69c9ff117e25e4d72da))

- Add valid/invalid fixtures and prose rules ([#3](https://github.com/justmatias/mstack/pull/3),
  [`a3db40a`](https://github.com/justmatias/mstack/commit/a3db40aee80864abc3b9f69c9ff117e25e4d72da))

### Refactoring

- Move fixtures under fixtures/valid and fixtures/invalid
  ([#3](https://github.com/justmatias/mstack/pull/3),
  [`a3db40a`](https://github.com/justmatias/mstack/commit/a3db40aee80864abc3b9f69c9ff117e25e4d72da))


## v1.0.0 (2026-11-19)

- Initial Release
