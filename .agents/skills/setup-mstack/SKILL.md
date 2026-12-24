---
name: setup-mstack
description: "Install or update mstack on this machine for Claude Code, Cursor, Codex, Gemini CLI or Antigravity: skills, rules and subagents. Compares each item with what is already installed, shows one plan, and asks only where the user's own setup differs. Use for /setup-mstack ($setup-mstack in Codex), set up mstack, install mstack, update mstack, or after pulling a new version of the mstack repo."
disable-model-invocation: true
---

# Set up mstack

**Practices, not domain**: a combined skill or rule keeps coding practices only, never business names, rules, values, URLs or verbatim code from the user's version. Details: `skills/toolkit/sync/references/principles.md` in this checkout.

This skill runs from the mstack checkout (`<mstack>`, the folder with `skills/` and `rules/`) and is never installed. Installing and updating are the same run. Use ordinary file tools and the machine's shell (PowerShell on native Windows).

## Done means

1. Every selected tool loads the mstack skills, rules and agents.
2. Text outside managed rule blocks is unchanged.
3. Everything replaced is backed up, and every difference from the user's setup was their decision.
4. Verification confirms no missing items, no unexpected duplicates across shared folders, no frontmatter other than `paths` in Claude Code rules, valid managed rule blocks, and valid Antigravity skill discovery.

## Never break

- **Ask before you write.** Show one plan (step 3) and change nothing until it is approved.
- **Back up before you replace or remove:** move the old item into `<the item's folder>/.mstack-backups/<YYYYMMDD-HHMMSS UTC>/` (for example `~/.claude/skills/.mstack-backups/20261120-101500/sync/`). Rules and agents go beside their folder instead, into `<its parent>/.mstack-backups/<timestamp>/rules/` or `.../agents/`, because tools load every file under those folders (Codex reports a duplicate agent role). Never `<name>.bak`. Back up a shared file (`AGENTS.md`, `GEMINI.md`) whole.
- **Never silently overwrite the user's edits** (step 4).
- **Never write a secret.**
- **Never hand-edit `~/.claude.json` or Cursor's settings database.**

## 1. Find out where things go

Ask which tools to configure: Claude Code, Cursor, Codex, Gemini CLI or Antigravity, or a combination. Gemini CLI and Antigravity share `~/.gemini`, so both are the `gemini` target. Resolve each user folder from the user's home directory, using `CODEX_HOME` instead of `~/.codex` when set in the shell that runs Codex.

| Item | Claude Code | Cursor | Codex | Gemini CLI and Antigravity |
| --- | --- | --- | --- | --- |
| Skills (`skills/<group>/<name>/`, installed flat) | `~/.claude/skills/`, see linking | `~/.cursor/skills/`, see sharing | `~/.agents/skills/` in the home where Codex runs | `~/.agents/skills/` |
| Antigravity skill discovery | — | — | — | `~/.gemini/config/skills.json` registers `~/.agents/skills/` |
| Agents (`agents/<name>.md`) | `~/.claude/agents/` | `~/.cursor/agents/`, see sharing | `<codex>/agents/<name>.toml` | `~/.gemini/config/agents/` (Antigravity) |
| Rules (`rules/<group>/<name>.mdc`, installed flat) | `~/.claude/rules/<name>.md` | pasted into Cursor Settings → Rules → User Rules | a managed block in `<codex>/AGENTS.md` | a managed block in `~/.gemini/GEMINI.md` |

- **Sharing:** Cursor loads the skills in `~/.claude/skills/` and `~/.agents/skills/`, so it gets its own copy only when none of Claude Code, Codex, Gemini CLI or Antigravity is selected. It uses Claude Code's agents when both are selected. Gemini CLI and Antigravity load `~/.agents/skills/` too, so they share Codex's copy. Flag duplicates a selected tool can see, including copies in `~/.gemini/skills/`, `~/.gemini/config/skills/`, `~/.gemini/antigravity/skills/` and `~/.gemini/antigravity-cli/skills/`, which can shadow the shared one.
- **Linking:** when Claude Code is selected together with Codex, Gemini CLI or Antigravity, and both skills folders are in the same home, keep one copy. `~/.agents/skills/<name>/` holds the files, and `~/.claude/skills/<name>` is a link to it: a junction on Windows (`New-Item -ItemType Junction -Path <link> -Target <folder>`), a symlink elsewhere (`ln -s <folder> <link>`). Otherwise install a copy.
  - Link each mstack skill, never the whole folder: other tools keep their own items in both folders.
  - Install and update the files in `~/.agents/skills/` only.
  - An existing copy in `~/.claude/skills/` becomes a link when it matches the other copy or an older mstack version. When the user edited it, ask first (step 4).
  - To remove or rename a skill, back up the files and remove the link itself: `cmd /c rmdir <link>` on Windows, `rm <link>` with no trailing slash elsewhere. Never delete recursively through a link, which can delete the files it points to.
- **Gemini CLI and Antigravity:** the same rules block as Codex goes in `~/.gemini/GEMINI.md`, which both read ([Gemini CLI](https://geminicli.com/docs/cli/gemini-md/), [Antigravity](https://antigravity.google/docs/rules-workflows)). Agents install unchanged into Antigravity's `~/.gemini/config/agents/` ([subagents](https://antigravity.google/docs/subagents)); Gemini CLI's `~/.gemini/agents/` is not a target.
- **Antigravity skill discovery:** register the shared `~/.agents/skills/` folder in `~/.gemini/config/skills.json` with an `entries` item whose path is `~/.agents/skills`. Antigravity reads this manifest in addition to its standard folders. If the manifest already exists, preserve its other entries and back it up before changing it; ask first if it contains user-specific edits.
- **Codex agents:** TOML with `name` and `description` from the Markdown frontmatter and `developer_instructions` from its body; keep any upstream credit as TOML comments.
- **Codex and Gemini instructions:** for Codex, use a non-empty `<codex>/AGENTS.override.md` if present, since Codex prefers it. Render each `<mstack>/rules/**/*.mdc` sorted by filename and wrap them in a single `<!-- mstack:begin -->` ... `<!-- mstack:end -->` block, following the rule rendering format in `docs/setup/agent-assets.md`. Replace the existing block or append it after the user's text. Show malformed or duplicated markers and the proposed repair for approval first.

Formats and destinations: `docs/setup/agent-assets.md`.

## 2. Compare what is there

Compare each item with the installed one (`diff -ru` for folders, `diff -u` for files; ignore `.DS_Store`, `__pycache__`, `.mstack-backups`). For Antigravity, check whether `~/.gemini/config/skills.json` has an `entries` item for `~/.agents/skills`; keep every other entry. Compare rules in their rendered installed form (frontmatter and `## Checks` removed, `Applies to files matching ...` prepended from `globs`, and upstream credit appended per `docs/setup/agent-assets.md`; Claude Code rules turn `globs` into `paths` frontmatter instead).

- **Missing:** install it, linked where linking applies.
- **A broken link, a link elsewhere, or a copy where a link belongs:** fix it as linking says.
- **Same:** nothing to do.
- **Different:** check `git -C <mstack> log -p -- <path>` (add `--follow` for a rule, which may have moved between folders). If the installed copy equals an older mstack version, update it with a backup without asking. Otherwise the user edited it or it is someone else's item with the same name: ask (step 4).
- **Old setup leftovers:** a symlink into a checkout (replace with a copy), a renamed skill (`integrate-skills` → `integrate`, `reflect-rules` → `reflect`, `correct-rules` → `correct`, `sync-rules` → `sync`, `review` → `diff-review`, `declutter` → `lean-review`, `rework-prompt` → `rework`, `full-stop` → `ship`), a removed skill (`recall`, `blast-radius`, `tdd`, `to-questionnaire`, `full-send`), or an extra copy in a compatibility folder. Before proposing removal, confirm the old copy matches mstack's history and each tool can find the replacement.
- **Similar:** another installed item doing the same job under another name. An installed name that an mstack item's `metadata.adapted-from*` credits is one. For the rest, compare names and descriptions. Read both before recommending. A same-name overlap shows as **Different**: recommend **Combine**.

For Codex and Gemini, compare only the managed rule block.

## 3. Show the plan and wait

One table, one row per item that needs something: name, kind, what it does in one line, what you found, what you will do. Say in one line how many items are already the same. Mark rows that need an answer, and wait for approval.

## 4. Ask about each difference

For each **Different** or **Similar** item and each leftover to remove, ask one at a time: what each version does, what differs in plain words and which side changed, the parts of the diff that matter, and your recommendation with one line of why.

Choices: **keep** theirs, **update** to mstack's, **replace** a similar item with mstack's, **add** mstack's beside it, or **combine**. To combine, draft outside the repo and every tool folder: start from mstack's version, bring over what only theirs has, keep `name` equal to the folder, keep any upstream credit, and keep `../sync/references/` links working. Show the diff against both and install only after approval.

## 5. Apply and check

1. Apply what was approved, backing up first.
   For Antigravity skill discovery, create `~/.gemini/config/skills.json` with `{"entries": [{"path": "~/.agents/skills"}]}` when it is missing. When it exists, merge the entry into its `entries` array without removing other paths.
2. **Cursor rules:** print the approved rules as one plain-text block (each `description` as a heading, then the rendered text) for the user to paste into Cursor Settings → Rules → User Rules.
3. Verify the installed setup for every selected tool:
   - every mstack skill is present in the expected folder, as a working link where linking applies, and has valid `SKILL.md` frontmatter (`name` matching folder, non-empty `description`) and working relative links;
   - no selected tool loads duplicate copies of the same skill across folders it reads;
   - Antigravity's `~/.gemini/config/skills.json` registers `~/.agents/skills`;
   - Claude Code rules match the rendered `.mdc` rules, with `paths` as their only frontmatter;
   - Codex and Gemini global instructions each have one valid `<!-- mstack:begin -->` ... `<!-- mstack:end -->` block matching the rendered rules;
   - agents are installed in each selected tool's expected format and folder.
   Fix every gap and note any intentional differences the user chose to keep.

## 6. Reply

A short list, empty lines left out:

- Added / updated / combined / replaced / kept, by kind; removed leftovers and duplicates.
- Environment variables to set (every `${VAR}` an installed item uses).
- Cursor rules printed, or skipped.
- Backup folders.
- Open a new session in each configured tool. Later, run `/repair` (`$repair` in Codex) to check for drift and fix gaps.
