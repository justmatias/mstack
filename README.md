# mstack

Skills, rules and agents for AI coding tools. Setup installs them on your machine. Doctor checks for missing, duplicate or outdated copies.

**New here?** [`docs/workflow.md`](docs/workflow.md) walks through the whole workflow: setting up a machine, adopting rules as checks in a repo, and the daily loop.

## From an issue to a pull request

`/ship` takes a GitHub issue or a Markdown spec to a pull request that is ready for you to merge, by running the other skills in order:

```text
/ship 123                    # a GitHub issue
/ship docs/specs/export.md   # a Markdown spec
/ship 123 full               # set the mode for one run
```

```mermaid
flowchart TD
    source["Issue or spec"] --> brief["<b>1. Frame</b><br/>brief: criteria and<br/>how to prove each"]
    brief -. "too big" .-> split["split into issues,<br/>ship the first"]
    brief --> decide["<b>2. Decide</b><br/>architect (full mode),<br/>grill-me (open decisions)"]
    decide --> approve{{"You approve the brief"}}
    approve --> build["<b>3. Build</b><br/>lean, AEL contract"]
    build --> prove["<b>4. Prove</b><br/>each criterion, before and after<br/>open-pr as draft"]
    prove --> review["<b>5. Review</b><br/>review-loop + babysit-pr"]
    review -- "findings" --> build
    review -- "all clear" --> report["<b>6. Hand off</b><br/>value, visual proof, criteria"]
    report --> merge{{"You merge"}}
```

It runs **lite** by default, which asks you only about decisions that change the result. **Full** adds a design step, your approval of every brief and up to three review rounds. High-risk changes, such as auth or migrations, always run full. AEL, rulepack and CI steps run only in repositories that are set up for them. [`docs/workflow.md`](docs/workflow.md#ship-an-issue-or-a-spec) covers the modes and the settings.

## What's inside

| Folder | What it is |
| --- | --- |
| `rules/` | Guidance in prose (`.mdc`) for decisions automated checks leave open. |
| `lint/` | The checks that enforce those rules (ast-grep). |
| `skills/` | Agent skills, grouped by topic (`skills/<group>/<name>/`). Installed flat, one folder per skill. |
| `agents/` | Optional subagent definitions ([format and install behavior](docs/setup/agent-assets.md)). |
| `src/mstack/` | [CLI reference](src/mstack/README.md) for setup, diagnostics and rule checks. |

## Getting started

You need git, [`uv`](https://docs.astral.sh/uv/), and at least one of Claude Code, Cursor, Codex, Gemini CLI or Antigravity.

**1. Clone and run the setup.**

```bash
git clone https://github.com/justmatias/mstack
cd mstack
claude "set up mstack"
```

The setup skill lives in `.agents/skills/setup-mstack/`, the project skills folder Codex, Cursor and opencode load: there, run `/setup-mstack` (`$setup-mstack` in Codex). Claude Code only loads `.claude/skills/`, so it finds the skill through `CLAUDE.md`, which imports `AGENTS.md`; ask it to *"set up mstack"*. Any other agent that reads `AGENTS.md` works the same way. The agent installs the `mstack` CLI, asks which tools you use, compares every skill, rule and agent with what you already have, shows one plan, and asks only where your own setup differs. Anything it replaces is backed up to `<folder>/.mstack-backups/<timestamp>/`, and a rule beside its rules folder, where no tool loads it.

| You use | Skills and agents go to | Rules go to |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/`, `~/.claude/agents/` | `~/.claude/rules/` |
| Cursor | `~/.cursor/skills/`, `~/.cursor/agents/` | Cursor Settings → Rules (the skill prints them for you to paste) |
| Codex | `~/.agents/skills/`, `~/.codex/agents/` | a managed block in `~/.codex/AGENTS.md` |
| Gemini CLI, Antigravity | `~/.agents/skills/` (registered in `~/.gemini/config/skills.json` for Antigravity), `~/.gemini/config/agents/` (Antigravity) | a managed block in `~/.gemini/GEMINI.md` |

Cursor uses the skills from Claude Code or Codex and the agents from Claude Code. If all three are set up, doctor warns about the two skill copies Cursor can see. Gemini CLI and Antigravity share `~/.gemini` and are one target, `gemini`; they use the same `~/.agents/skills/` copy as Codex (with `~/.gemini/config/skills.json` registering it for Antigravity), and doctor warns about a skill also copied into one of their own skill folders. `mstack platform` prints the tool folders, including the `CODEX_HOME` override for `~/.codex`.

**2. Use the skills in your projects.** Setup leaves existing editor hooks untouched. For automated checks, install [rulepack](https://github.com/justmatias/rulepack) separately.

Skills live in six groups, which setup flattens on install:

| Group | Skills |
| --- | --- |
| `toolkit/` | `sync`, `reflect`, `correct`, `integrate`, `repair`, `agent-text-audit` |
| `planning/` | `grill-me`, `sharpen`, `to-issues`, `research`, `architect`, `codebase-design`, `improve-codebase-architecture`, `codebase-audit` |
| `code/` | `lean`, `lean-review`, `no-comments`, `diff-review` |
| `shipping/` | `ship`, `open-pr`, `review-loop`, `babysit-pr`, `takeover`, `rework`, `modernize` |
| `session/` | `bro`, `unslop`, `ketchup`, `handoff`, `show-me-your-work` |
| `learning/` | `how`, `why`, `teach`, `show-me` |

| Skill | Use it to |
| --- | --- |
| `sync` | Adopt rules as checks in a repo: turn its prose rules (`.cursor/rules`, `AGENTS.md`, `CLAUDE.md`) into checks, and keep both in sync. |
| `reflect` | Turn the corrections and preferences from the current session into rules and checks. |
| `correct` | Find the mistakes that keep repeating in a repo and make each one impossible. |
| `integrate` | Bring skills or rules from a GitHub URL into `skills/` or `rules/`, merged into what already exists, with their license, credit and a check for each rule. |
| `agent-text-audit` | Audit agent-facing instructions, then keep, check, or drop each piece of guidance. |
| `diff-review` | Review a diff on two axes: the repo's rules (above all the `llm-review` ones no check covers) and the spec it was built from. |
| `improve-codebase-architecture` | Find architectural friction, compare refactoring candidates in a visual report, and explore a selected candidate. |
| `open-pr` | Open a pull request that is fast to review: problem-first title and body, a visual summary, before and after evidence, and a merge-danger note (one-way or two-way door, blast radius). |
| `review-loop` | Loop an independent reviewer over a change: pick the reviewer from the agents and CLIs available, answer each finding with the smallest fix or evidence-backed pushback, and stop on approval, a stuck dispute or a 3-round budget. |
| `babysit-pr` | Watch a pull request through CI and review with one watcher, verify each bot finding before acting, keep the PR small, and rebase when the base moves. |
| `ship` | Take a GitHub issue or a Markdown spec to a PR ready for you to merge ([the workflow](#from-an-issue-to-a-pull-request)). Never merges. |
| `takeover` | Finish someone else's PR, branch or agent thread toward its original goal: import their commits, modernize them, verify the result, and keep their credit. |
| `show-me-your-work` | Keep an append-only decision log for unattended work, audit it against the transcript, and have another model flag what you should look at. |
| `to-issues` | Move Markdown specs from the repo into GitHub issues, one per spec, with a permalink to the source and dependencies as issue references, then delete the files. Also splits an issue that bundles several specs. |
| `lean` | Build or simplify a change against its requirements. Reuse first, verify each cut and compare the resulting diff. Loads on its own. |
| `lean-review` | Shrink working code without changing what it does, one tested change at a time, following the repo's rules. |
| `modernize` | Bring an old pull request up to date and say honestly whether it should stay open: check what landed on the base since, pick MODERNIZE, REWORK or CLOSE, then rebase and push with `--force-with-lease`. |
| `architect` | Sketch types, signatures and module boundaries before code, compare two shapes, and pick the one with the clearest ownership. |
| `codebase-design` | Design deep modules with a shared vocabulary: small interfaces, clean seams, and tests through the interface. Deepen a cluster by dependency kind, and compare alternative interfaces. |
| `research` | Investigate a question against primary sources in a background agent and save the findings, with a source for each claim, as a Markdown file in the repo. |
| `bro` | Restate the last message in plain language, shorter and without jargon. |
| `how` | Explain how a part of the codebase works, from one read-only subagent, so you can change it with a clear mental model. |
| `why` | Answer why code is the way it is from its commits and PR discussions, citing what the authors wrote and marking inferences. |
| `teach` | Explain a change or subsystem plainly in one account, built on `how` and `why`. |
| `show-me` | Show the current topic visually: pseudocode, call or file trees, Mermaid, diffs, or one focused HTML page. |
| `unslop` | Cut AI tells from any writing, by numbered rules. |
| `sharpen` | Make a task deeper, not bigger, and rewrite the prompt to ask for it. |
| `ketchup` | Catch you up on what changed in this chat since your last message, and list every call waiting on you with a recommended pick. |
| `grill-me` | Interview you about a plan in rounds, with a recommended answer for each question, until every decision is settled. |
| `handoff` | Write a handoff document in the temp directory so a fresh agent can continue the work, with suggested skills and secrets redacted. |
| `rework` | Make a PR simpler while it still meets its issue: cut what the acceptance criteria do not need, verify it and push. A merged PR gets a follow-up PR. |
| `no-comments` | Delete comments that should not exist with the `comment-sicko` subagent, fix the code that caused them, and offer to encode real constraints as types, tests or lints. |
| `repair` | Close the gaps `mstack doctor` reports: reinstall the CLI, update drifted skills and rules with a backup, and rerun doctor until it is clean. |

**3. Verify.** `mstack doctor` checks the tools, CLI, checkout, and installed skills and rules for the selected tools. Use `mstack doctor --tool codex` for Codex alone, `--tool gemini` for Gemini CLI and Antigravity, or a comma-separated list for a mix. It prints the fix for each problem and exits 1 on any error. Run `/repair` (`$repair` in Codex) to apply fixes. `--online` also compares with the latest release.

Use `mstack cleanup` to preview old backups and their sizes, and `mstack cleanup --apply` to prune them. Cleanup keeps the newest batch in each location and only prunes other batches older than 30 days.

**4. Update.** `git pull` in the checkout, then run the setup again. Copies that only mstack changed update with a backup; it asks before touching your own edits.

## Use the checks in another repo

To run mstack's checks, declare this repo as a source, pinned to a release tag, select its packs, and lock it:

```toml
packs = ["mstack/python-core", "mstack/testing"]

[sources.mstack]
git = "https://github.com/justmatias/mstack"
ref = "vX.Y.Z"
```

Then run `rulepack packs lock` and commit `rulepack.lock`. [`packs.toml`](packs.toml) lists each pack's checks.

## Working on mstack

```bash
uv sync                          # dev dependencies
uv run pre-commit install        # installs the pre-commit hooks
uv run poe lint                  # every pre-commit hook on every file
uv run poe lint-rules            # rulepack lint: check tests, full scan and guards
uv run poe lint-rules-changed    # rulepack lint --changed: the scan covers only changed files
uv run poe test                  # pytest
```

The tasks are in `[tool.poe.tasks]` in `pyproject.toml`; `uv run poe` lists them.

The `rulepack` that lints this repo is a dev dependency, pinned in `pyproject.toml`. It brings ast-grep.

Rulepack loads warning and error rules from `lint/rules/`. The changed-file Rulepack scan treats warnings as failures. For a report-only review, run `uv run ast-grep scan -c lint/sgconfig.yml --filter '^review-' .`. Repositories that consume mstack can select `mstack/python-review` to enable the review warnings.

The import warning flags bare sibling imports such as `from . import feature` and deep relative imports such as `from .feature.implementation import Action`. Parent-relative imports already fail the blocking check. To also review absolute imports with three or more components, run `uv run python lint/helpers/review_imports.py --package app --package helpers .`. Pass each first-party top-level package with `--package`. Absolute imports from other packages are outside the check.

Prose rules use `## Checks` to declare how they are reviewed. An ast-grep check can stand alone or declare a link to a prose rule with `metadata.source`. `poe lint-rules` fails when:

- a check's own valid or invalid cases fail (`ast-grep test`), or the code breaks a check (`ast-grep scan`);
- a prose rule lacks a valid Checks section or a declared source link is invalid (`mstack coverage`);
- a skill in `skills/` has a broken frontmatter, a name that doesn't match its folder, a broken relative link, or is missing its upstream credit (`mstack skills-check`);
- a check in `lint/rules/` has no rule test with both `valid` and `invalid` cases, a rule test names no check, or two checks share an id (`mstack rule-tests-check`). `ast-grep test` alone passes when a check has no test.

`fixtures/valid/` is sample code that follows every rule; `fixtures/invalid/` breaks each one on purpose, and the tests prove every file there is still caught.

Planned work is tracked in [GitHub issues](https://github.com/justmatias/mstack/issues).

## CI and releases

`.github/workflows/ci.yml` runs the `lint`, `lint-rules`, `lint-rules-changed` (on pull requests) and `test` poe tasks on Python 3.12 and 3.13, `test` and `lint-rules` on macOS and Windows, plus pip-audit on the dependencies in `uv.lock`. `pr-title.yml` checks that PR titles follow [Conventional Commits](https://www.conventionalcommits.org/). To block merges on them, add both `Static checks` jobs as required status checks for `main`.

The release is prepared in the pull request: `release-prepare.yml` reads the PR title and runs [python-semantic-release](https://python-semantic-release.readthedocs.io/), which commits the version bump, `CHANGELOG.md` and `uv.lock` to the PR branch (`feat` is a minor bump, `fix` and `perf` a patch, `!` a major; other types release nothing). After the merge, the `Versioning` job in `ci.yml` tags that version on `main` and creates the GitHub release.
