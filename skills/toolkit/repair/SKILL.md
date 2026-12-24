---
name: repair
description: "Audit and repair installed mstack skills, rules and agents on this machine against a local mstack checkout: find missing, drifted, malformed or duplicate copies, apply fixes with a backup, ask before touching the user's own edits or software, and re-verify until clean. Use for /repair, audit mstack setup, fix drifted skills or rules, repair mstack, prune old mstack backups, or check if mstack is out of date."
disable-model-invocation: true
---

# Repair

Audit this machine's installed mstack skills, rules and agents against the local mstack checkout, fix the gaps with backups, and verify until clean. Change only what is out of line, never run a full interactive setup unless needed, and never overwrite or delete anything without a backup.

## 1. Locate the checkout and target tools

1. Find `<mstack>`: if the current workspace has `skills/`, `rules/` and `.agents/skills/setup-mstack/SKILL.md`, use it; otherwise ask the user for the path to their local mstack checkout.
2. Read `<mstack>/.agents/skills/setup-mstack/SKILL.md` and `<mstack>/docs/setup/agent-assets.md` for the authoritative destination folders, sharing rules and `.mdc` rendering rules.
3. Determine which tools to audit: use the tools the user named (`claude`, `cursor`, `codex`, `gemini`), or default to every tool whose user folder exists (`~/.claude`, `~/.cursor`, `$CODEX_HOME` or `~/.codex`, `~/.gemini`).

## 2. Audit the machine

Check every category below and record each finding with its severity (`error` or `warning`) and proposed fix. Never modify anything yet.

| Category | What to check | Fix | Ask first? |
| --- | --- | --- | --- |
| Checkout & tools | `git` available (and `gh` if used by skills); `<mstack>` is a git repo; check `git -C <mstack> status --porcelain` for uncommitted changes. If the user asked about updates, compare local `HEAD`/tags against `git -C <mstack> ls-remote --tags origin` | Report missing tools or uncommitted work (never commit, stash or discard). If behind and clean on the default branch, propose `git -C <mstack> pull --ff-only` | Yes, to install tools or pull the checkout |
| Skills installed & drift | Every `<mstack>/skills/<group>/<name>/` exists in the expected flat folder (`~/.claude/skills/`, `~/.cursor/skills/` if not sharing, `~/.agents/skills/` for Codex/Gemini/Antigravity) and matches `<mstack>` | Step 3, for missing or drifted items only | Depends on state |
| Skill links | Where the linking rule of `setup-mstack` applies, each `~/.claude/skills/<name>` is a link to `~/.agents/skills/<name>` that resolves. A broken link, a link elsewhere or a separate copy is a finding | Relink as `setup-mstack` describes | Yes, for user edits in a separate copy |
| Skill validity | Each installed `SKILL.md` has valid YAML frontmatter, `name` matching the folder, non-empty `description`, and working relative links | Reinstall mstack skills via step 3; for user-owned skills, propose the smallest fix | Yes, for user-owned skills |
| Duplicate skills | Cursor loads `~/.claude/skills/`, `~/.cursor/skills/` and `~/.agents/skills/`; Gemini CLI and Antigravity load `~/.agents/skills/` plus `~/.gemini/skills/`, `~/.gemini/config/skills/`, `~/.gemini/antigravity/skills/` and `~/.gemini/antigravity-cli/skills/` | Back up and remove redundant copies only when every selected tool can still load one copy | Yes, for any personal edits |
| Antigravity discovery | When `gemini` is selected, `~/.gemini/config/skills.json` contains an `entries` item with `"path": "~/.agents/skills"` | Create the manifest if missing, or back up and merge the entry while preserving other entries | Yes, if the manifest exists and has user edits |
| Claude Code rules | Every `<mstack>/rules/**/*.mdc` exists at `~/.claude/rules/<name>.md` and matches the Claude Code rendering, with `paths` as its only frontmatter | Step 3 (or rewrite from rendered `.mdc` with a backup if other frontmatter is present) | Depends on state |
| Codex & Gemini rules | Active Codex file (non-empty `<codex>/AGENTS.override.md`, else `<codex>/AGENTS.md`) and `~/.gemini/GEMINI.md` each contain exactly one well-formed `<!-- mstack:begin -->` ... `<!-- mstack:end -->` block matching the rendered combined rules | Replace only the managed block (or append if missing), preserving all user text outside it | Yes, for malformed markers or user edits inside the block |
| Agents | Claude Code (`~/.claude/agents/`), Cursor (`~/.cursor/agents/` if not sharing), Codex (`<codex>/agents/*.toml`), Antigravity (`~/.gemini/config/agents/`) match `<mstack>/agents/` | Step 3 | Depends on state |
| Backups | Look for `.mstack-backups/` placed *inside* a `rules/` or `agents/` folder (tools load files inside those folders). If the user asked to prune old backups, find timestamped `<YYYYMMDD-HHMMSS>` batches older than 30 days across tool folders while keeping the newest batch in each location | Move misplaced batches to `<folder's parent>/.mstack-backups/<timestamp>/rules/` or `.../agents/`. Preview sizes and prune eligible batches when asked | No for moving misplaced backups; yes before deleting old backups |

If nothing is out of line, say so in one line and stop.

## 3. Classify each missing or drifted item

For each skill, rule or agent that differs from `<mstack>`, compare the installed copy with `<mstack>` and its git history (`git -C <mstack> log -p -- <path>`, adding `--follow` for a rule), following steps 2 and 4 of `setup-mstack`:

| What you find | Action |
| --- | --- |
| Not installed | Install it, without asking |
| Installed copy matches an older mstack commit (only mstack moved on) | Update it with a backup, without asking |
| Installed copy has changes mstack never had (user's own edit) | Ask with the diff and a recommendation: keep, update or combine. Keeping leaves intentional drift, and that is fine |

Always:

- **Back up first**, into `<folder>/.mstack-backups/<YYYYMMDD-HHMMSS UTC>/<name>`. Place rule and agent backups beside their folder (`<folder's parent>/.mstack-backups/<timestamp>/rules/<name>` or `.../agents/<name>`) so tools never load them. Back up shared files (`AGENTS.md`, `GEMINI.md`, `skills.json`) whole. Never `<name>.bak`.
- For a linked skill, back up and replace the files in `~/.agents/skills/` and leave the link in place. Never move the link into backups instead of the files, or delete recursively through it.
- Render `.mdc` rules strictly according to `<mstack>/docs/setup/agent-assets.md`.
- Respect `<mstack>/.agents/skills/setup-mstack/SKILL.md` folder-sharing rules for the selected tools.

## 4. Show the plan and wait

Before changing anything, show one table: each finding, the fix you will apply, and whether it needs an answer. Wait for approval of the batch, and ask items that need a decision one at a time with your recommendation and one line of why.

## 5. Apply and verify again

Apply the approved fixes in this order: tools, checkout update (if requested; re-audit drift after pulling), misplaced backups, then installed skills, rules, agents and manifests. Re-run the step 2 checks until no errors remain (stop after two rounds that fix nothing and report what is left and why).

## 6. Reply

A short list, leaving out empty lines:

- Findings before and after: error and warning counts.
- Fixed: each item and what closed it (for example "`drift skill sync`: updated, backed up").
- Left on purpose: each remaining difference and why.
- Needs the user: what only they can do (install a tool, paste Cursor rules, open a new session so tools reload skills).
- Backups: paths created or pruned.
