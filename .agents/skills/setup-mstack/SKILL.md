---
name: setup-mstack
description: "Install or update mstack on this machine for Claude Code, Cursor, Codex, Gemini CLI or Antigravity: the CLI, skills, rules, subagents and settings. Compares each item with what is already installed, shows one plan, and asks only where the user's own setup differs. Use for /setup-mstack ($setup-mstack in Codex), set up mstack, install mstack, update mstack, or after pulling a new version of the mstack repo."
disable-model-invocation: true
---

# Set up mstack

**Practices, not domain**: a combined skill or rule keeps coding practices only, never business names, rules, values, URLs or verbatim code from the user's version. Details: `skills/toolkit/sync/references/principles.md` in this checkout.

This skill runs from the mstack checkout (`<mstack>`, the folder with `skills/` and `rules/`) and is never installed. Installing and updating are the same run. Use ordinary file tools and the machine's shell (PowerShell on native Windows).

## Done means

1. `mstack --help` works from any folder, and `mstack --version` matches `<mstack>/pyproject.toml`.
2. Every selected tool loads the mstack skills, rules and agents.
3. Every setting mstack ships is configured, without losing any of the user's keys or lines.
4. Everything replaced is backed up, and every difference from the user's setup was their decision.
5. `mstack doctor` reports no errors.

## Never break

- **Ask before you write.** Show one plan (step 3) and change nothing until it is approved.
- **Back up before you replace or remove:** move the old item into `<the item's folder>/.mstack-backups/<YYYYMMDD-HHMMSS UTC>/` so `mstack cleanup` can prune it (for example `~/.claude/skills/.mstack-backups/20261120-101500/sync/`). Rules and agents go beside their folder instead, into `<its parent>/.mstack-backups/<timestamp>/rules/` or `.../agents/`, because tools load every file under those folders (Codex reports a duplicate agent role). Never `<name>.bak`. Back up a shared file (`settings.json`, `hooks.json`, `AGENTS.md`, `GEMINI.md`) whole.
- **Never silently overwrite the user's edits** (step 4).
- **Never write a secret.** `${VAR}` placeholders in `settings/` stay as they are.
- **Never hand-edit `~/.claude.json` or Cursor's settings database.**

## 1. Find out where things go

Ask which tools to configure: Claude Code, Cursor, Codex, Gemini CLI or Antigravity, or a combination. Gemini CLI and Antigravity share `~/.gemini`, so both are the `gemini` target. Run `uv run mstack platform` in `<mstack>` and use the paths it prints, including `CODEX_HOME` when set in the shell that runs Codex.

| Item | Claude Code | Cursor | Codex | Gemini CLI and Antigravity |
| --- | --- | --- | --- | --- |
| Skills (`skills/<group>/<name>/`, installed flat) | `~/.claude/skills/` | `~/.cursor/skills/`, see sharing | `~/.agents/skills/` in the home where Codex runs | `~/.agents/skills/` |
| Agents (`agents/<name>.md`) | `~/.claude/agents/` | `~/.cursor/agents/`, see sharing | `<codex>/agents/<name>.toml` | `~/.gemini/config/agents/` (Antigravity) |
| Rules (`rules/<name>.mdc`) | `~/.claude/rules/<name>.md` | pasted into Cursor Settings → Rules → User Rules | a managed block in `<codex>/AGENTS.md` | a managed block in `~/.gemini/GEMINI.md` |
| Settings (`settings/<tool>.json`) | merged into `~/.claude/settings.json` | merged into `~/.cursor/hooks.json` | merged into `<codex>/hooks.json` | merged into `~/.gemini/settings.json` (Gemini CLI only) |

- **Sharing:** Cursor loads the skills in `~/.claude/skills/` and `~/.agents/skills/`, so it gets its own copy only when none of Claude Code, Codex, Gemini CLI or Antigravity is selected. It uses Claude Code's agents when both are selected. Gemini CLI and Antigravity load `~/.agents/skills/` too, so they share Codex's copy. Doctor reports a duplicate a selected tool can see, including copies in `~/.gemini/skills/`, `~/.gemini/config/skills/`, `~/.gemini/antigravity/skills/` and `~/.gemini/antigravity-cli/skills/`, which can shadow the shared one.
- **Gemini CLI and Antigravity:** the same rules block as Codex goes in `~/.gemini/GEMINI.md`, which both read ([Gemini CLI](https://geminicli.com/docs/cli/gemini-md/), [Antigravity](https://antigravity.google/docs/rules-workflows)). Agents install unchanged into Antigravity's `~/.gemini/config/agents/` ([subagents](https://antigravity.google/docs/subagents)); Gemini CLI's `~/.gemini/agents/` is not a target. Merge `settings/gemini.json` only when the user selects Gemini CLI. Skip it for Antigravity alone because [Antigravity hooks](https://antigravity.google/docs/hooks/) use a different format.
- **Codex agents:** TOML with `name` and `description` from the Markdown frontmatter and `developer_instructions` from its body; keep any upstream credit as TOML comments.
- **Codex instructions:** use a non-empty `<codex>/AGENTS.override.md` if present, since Codex prefers it. `uv run mstack render-rule --combined <mstack>` prints the block, for Codex and for `~/.gemini/GEMINI.md`. Replace the existing block or append it after the user's text. Show malformed or duplicated markers and the proposed repair for approval first.
- **Codex hooks:** if `<codex>/config.toml` already has inline `[hooks]`, merge there to keep one hook source. Ask the user to review and trust the installed hooks.

Formats and destinations: `docs/setup/agent-assets.md`.

## 2. Compare what is there

Compare each item with the installed one (`diff -ru` for folders, `diff -u` for files; ignore `.DS_Store`, `__pycache__`, `.mstack-backups`). Compare rules in installed form: `uv run mstack render-rule <mstack>/rules/<name>.mdc`. Always install that output, never a hand conversion, so doctor can detect drift.

- **Missing:** install it.
- **Same:** nothing to do.
- **Different:** check `git -C <mstack> log -p -- <path>`. If the installed copy equals an older mstack version, update it with a backup without asking. Otherwise the user edited it or it is someone else's item with the same name: ask (step 4).
- **Old setup leftovers:** a symlink into a checkout (replace with a copy), a renamed skill (`integrate-skills` → `integrate`, `reflect-rules` → `reflect`, `correct-rules` → `correct`, `sync-rules` → `sync`, `review` → `diff-review`, `declutter` → `lean-review`), a removed skill (`recall`), or an extra copy in a compatibility folder. Before proposing removal, confirm the old copy matches mstack's history and each tool can find the replacement.
- **Similar:** another installed item doing the same job under another name. Start from [known-overlaps.json](references/known-overlaps.json), else compare names and descriptions and read both. A same-name overlap shows as **Different**: recommend **Combine**.

For merged items (settings, the Codex and Gemini blocks), only what mstack ships counts. List every key you would add or change, with old and new values.

## 3. Show the plan and wait

One table, one row per item that needs something: name, kind, what it does in one line, what you found, what you will do. Say in one line how many items are already the same. Mark rows that need an answer, and wait for approval.

## 4. Ask about each difference

For each **Different** or **Similar** item and each leftover to remove, ask one at a time: what each version does, what differs in plain words and which side changed, the parts of the diff that matter, and your recommendation with one line of why.

Choices: **keep** theirs, **update** to mstack's, **replace** a similar item with mstack's, **add** mstack's beside it, or **combine**. To combine, draft outside the repo and every tool folder: start from mstack's version, bring over what only theirs has, keep `name` equal to the folder, keep any upstream credit, and keep `../sync/references/` links working. Show the diff against both and install only after approval.

## 5. Apply and check

1. **CLIs first.** If `mstack --version` does not match, run `uv tool install --editable <mstack> --reinstall`. Install rulepack from the revision in `[tool.mstack] rulepack` of `<mstack>/pyproject.toml`: `uv tool install --force git+https://github.com/justmatias/rulepack@<revision>`, skipping it when `rulepack --version` already reports that tag. If `uv` is missing, give the install command from <https://docs.astral.sh/uv/>.
2. Apply what was approved, backing up first. Merge settings in their JSON or TOML format: objects by key, lists by union. A hook command that runs `hook post-edit` or `hook stop` through `mstack` is from an older setup: change `mstack` to `rulepack` in place instead of adding a second entry.
3. **Cursor rules:** print the approved rules as one plain-text block (each `description` as a heading, then the rendered text) for the user to paste into Cursor Settings → Rules → User Rules.
4. Run `mstack doctor --tool <names,comma-separated>`. Fix every error and rerun. Mention warnings, including drift on items the user kept. Then verify the resulting settings and agents for each selected tool.

## 6. Reply

A short list, empty lines left out:

- Added / updated / combined / replaced / kept, by kind; removed leftovers and duplicates.
- Keys written in `settings.json`, `hooks.json` or `config.toml`.
- Environment variables to set (every `${VAR}` an installed item uses).
- Cursor rules printed, or skipped.
- Backup folders.
- Open a new session in each configured tool. Later, `mstack doctor` shows drift and `/repair` (`$repair` in Codex) fixes it.
