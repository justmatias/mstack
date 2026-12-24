# How to use mstack

This is the end-to-end workflow: set up a machine once, adopt rules as checks in a repo, then turn recurring corrections into automated checks or guidance for review. The [README](../README.md) has the reference tables; [`src/mstack/README.md`](../src/mstack/README.md) documents every command and flag.

mstack works the same on Linux, macOS and Windows, with Claude Code, Cursor or both, so you can bring it to any machine you work on.

## The idea in one picture

```mermaid
flowchart LR
    rule["Prose rule<br/>rules_dir/*.mdc"] -- "## Checks" --> check["Check<br/>ast-grep, import-linter,<br/>a pre-commit hook"]
    rule -- "enforcement: llm-review" --> review["review skill"]
    check -. "optional metadata.source" .-> rule
    check --> lint["rulepack lint<br/>pre-commit, CI"]
    correction["You correct an agent"] --> reflect["reflect / correct"]
    reflect --> rule
    reflect --> check
```

- An `.mdc` file gives agents guidance for decisions that automated checks leave open.
- Each rule ends with a `## Checks` section that names how it is enforced: `enforced-by: <id>` (an ast-grep rule or an import-linter contract), `enforced-by-hook: <id>` (a pre-commit hook such as gitleaks), or `enforcement: llm-review` (a judgment call that only a reviewer can check).
- A check can stand on its own. If an ast-grep check declares `metadata.source`, `mstack coverage` verifies the prose file exists and lists the check.
- `rulepack lint` runs the checks' own tests, the scan, invalid fixture checks and pack manifest validation, and `mstack coverage` checks that prose and checks agree. In this repo, `uv run poe lint-rules` runs both, the same way locally, in pre-commit and in CI.

## 1. Set up a machine (once per machine)

You need git, [`uv`](https://docs.astral.sh/uv/), and Claude Code or Cursor.

```bash
git clone https://github.com/justmatias/mstack
cd mstack
claude "set up mstack"          # Cursor, opencode: /setup-mstack; Codex: $setup-mstack
```

The setup skill (`.agents/skills/setup-mstack/`) runs from the checkout and is never installed. It:

1. installs the `mstack` CLI (`uv tool install --editable <checkout>`);
2. asks which tools you use, and runs `mstack platform` to find their folders;
3. compares every skill, rule and agent with what you already have, and shows one plan;
4. asks only where your own setup differs, backs up anything it replaces to `<folder>/.mstack-backups/<timestamp>/` (a rule or an agent beside its folder, where no tool loads it), and applies the plan;
5. runs `mstack doctor` until it reports no errors.

Rules reach Claude Code as `~/.claude/rules/<name>.md`, in the form `mstack render-rule` prints. Cursor keeps user rules in its settings, so for Cursor the skill prints them for you to paste.

**Verify any time:** `mstack doctor` checks the tools, the CLI, the checkout, every skill and rule, and whether an installed copy drifted from the checkout. `/repair` applies the fixes it prints.

## 2. Adopt rules as checks in a repo (once per repo)

1. **Install [rulepack](https://github.com/justmatias/rulepack) separately** if you want automated checks. Follow its setup guide for project configuration and CI.
2. **Turn the existing rules into checks.** Run `/sync`. It reads the repo's rules (`.cursor/rules/`, `AGENTS.md`, `CLAUDE.md`, copilot instructions), splits them into atomic statements, and sorts each one into **pattern** (ast-grep), **architecture** (import-linter) or **judgment** (`llm-review`). For each checkable rule it writes the check, its tests and a synthetic copy of a real past mistake that the check must catch. Nothing is written before you approve the plan.
3. **Pick the severity.** A new check with no existing violations ships as `error`. A check that existing code still breaks ships as `warning`: the full scan tolerates the old instances, while the changed-files scan fails on new or touched code.

Run `rulepack config` to see the check paths the repo uses, from `.rulepack.toml`. `mstack coverage` reads the prose rules from `.cursor/rules/` unless `--rules-dir` names another folder (`rules/` in this repo).

## 3. The daily loop

```mermaid
flowchart TD
    write["Agent writes code<br/>(reads the rules)"] --> local["rulepack lint --changed<br/>pre-commit on staged files"]
    local --> pr["Pull request<br/>CI: full + changed-files scan"]
    pr --> rev["/diff-review<br/>rules + spec"]
    rev --> merge["Merge"]
    write -. "you correct it" .-> refl["/reflect at the end of the session"]
    rev -. "the same finding again" .-> corr["/correct or /sync"]
    refl --> rules["Check or prose rule"]
    corr --> rules
    rules --> write
```

1. **Write.** The agent follows its installed rules. Repository-specific review guidance lives in `rules/`. Point Claude Code at the relevant files when you want it to apply them.
2. **Check locally.** `rulepack lint --changed` (or `uv run poe lint-rules-changed` in this repo) scans only what you changed, and warnings fail. The pre-commit hooks do the same on staged files.
3. **Open the pull request.** CI runs the full scan and the changed-files scan. Commit messages follow Conventional Commits.
4. **Review.** `/diff-review <base>` reviews the diff on two separate axes: **Standards** (the repo's rules, above all the `llm-review` ones no check covers, plus a baseline of code smells) and **Spec** (does it do what the issue or spec asked?).
5. **Simplify, if needed.** `/lean-review` makes working code smaller without changing what it does, one tested change at a time.

### Ship an issue or a spec

`/ship <issue or spec.md>` runs this loop for you, from the source to a pull request ready to merge. The [README](../README.md#from-an-issue-to-a-pull-request) has the diagram. It never merges.

| | Lite (default) | Full |
| --- | --- | --- |
| Asks you | Only decisions that change the result | Every open decision |
| You approve the brief | Only when it asked something | Always |
| Design with `architect` | No | When the change crosses modules |
| Independent review | 1 round | Up to 3 rounds, 5 for sensitive changes |

A run switches to full on its own when the change is high risk or when a lite review finds a blocker. Run it from a session on your strongest model, which leads. `/ship` then asks which models explore, build and review, recommending a fast, a mid-tier and the strongest one (in Claude Code: Haiku, Sonnet and Opus). To stop it asking, name them in the command or put the `models` line below in your global instructions.

To change the defaults for a repository, add this section to its `AGENTS.md` or `CLAUDE.md`. Every line is optional:

```markdown
## Ship

- mode: full
- verify: `uv run poe lint` and `uv run poe test`
- high risk: `src/billing/`
- skip: rulepack
- models: explorer haiku, builder sonnet, reviewer opus
```

AEL runs when `.ael/` holds specs, rulepack when `.rulepack.toml` exists, and CI when the repository runs checks on pull requests. A step that does not apply is left out and named in the report. A step that applies but whose tool is missing stops the run.

#### On another machine or harness

`/ship` needs `git` and an authenticated [`gh`](https://cli.github.com/). Subagents, model choice, question tools and PR watchers are used when the harness has them.

- **Claude Code, Cursor, Codex, Gemini CLI, Antigravity:** [set up the machine](#1-set-up-a-machine-once-per-machine). In Codex the command is `$ship`.
- **Any other agent:** copy every `skills/<group>/<name>/` folder side by side into one folder, since the skills link to each other as siblings. Then tell the agent: "Follow `<folder>/ship/SKILL.md` for issue 123."

### When an agent gets something wrong

| Situation | Run | Result |
| --- | --- | --- |
| You corrected the agent during a session | `/reflect` at the end | Each durable correction becomes a check, review guidance, or a skill edit. You approve each row |
| The same mistake keeps coming back in a repo | `/correct` | Mines commits, reverts, review comments and exceptions, and fixes each repeated mistake at the highest level that works: architecture, then a check, then a test, then prose |
| You edited a rule or changed a declared check link | `/sync` | Brings prose and checks back in line, in both directions |
| A good skill or rule exists on GitHub | `/integrate <url>` | Merges it into what you already have, with its license and credit, and gives every imported rule a check |

### Exceptions

When a check is wrong for one line, suppress it on that line only, with a reason, an expiry date and a human's approval:

```python
# rule-exception: reason="third-party legacy API" expires=2027-03-31 approved-by=@user
# ast-grep-ignore: no-manual-init-boilerplate
```

Many exceptions to one rule mean the rule is wrong; `/correct` looks for that.

### Practices, not domain

Rules and checks hold coding practices, never business names, values, URLs or copied code. Secrets are gitleaks' job: add its pre-commit hook.

## 4. Keep machines up to date

1. `git pull` in the checkout.
2. Run the setup again (`claude "set up mstack"`). Copies only mstack changed are updated with a backup; it asks before touching your own edits.
3. `mstack doctor` confirms the result; `mstack doctor --online` also tells you when a newer release is out. `/repair` fixes whatever doctor reports, without running the full setup.

## 5. Work on mstack itself

```bash
uv sync                          # dev dependencies
uv run pre-commit install        # pre-commit hooks
uv run poe lint-rules-changed    # checks also run on pull requests
uv run poe test                  # pytest
```

- **Add a rule to mstack.** Put review guidance in `rules/<name>.mdc`. Put a new automated check and its cases under `lint/`. Add a sample that breaks the check under `fixtures/invalid/`. Code in `fixtures/valid/` must stay clean.
- **Add a skill:** a folder in a topic group, `skills/<group>/<name>/` (`toolkit`, `planning`, `code`, `shipping`, `session` or `learning`), with a `SKILL.md`; `mstack skills-check` validates it. An adapted skill carries its upstream credit in the frontmatter.
- **Agents** go in `agents/`. See [agent-assets.md](setup/agent-assets.md) for the format.
- **Planned work** is tracked in GitHub issues.
- **Releases** are automatic: each pull request gets a release commit from semantic-release, based on its title's Conventional Commits type (`feat` is a minor release, `fix` and `perf` a patch, `!` a major), and merging it tags the release.
