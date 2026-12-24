# Agent assets

`setup-mstack` installs files from the checkout. Each asset is a separate file, and folder README files are not installed.

## Agents

Put one Markdown file per agent in `agents/<name>.md`. Include frontmatter with `name` matching the filename and a `description` that tells the main agent when to use it. Optional Claude Code fields include `tools` and `model`.

The setup skill installs agents for Claude Code, Cursor or Antigravity (`~/.gemini/config/agents/`, unchanged). Cursor can use Claude Code's agents when both tools share a home. Codex agents use TOML and are converted during setup.

## Skills

Gemini CLI and Antigravity share the skills in `~/.agents/skills/` with Codex. To make that shared folder discoverable to Antigravity through its global customization manifest, `setup-mstack` registers it in `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    { "path": "~/.agents/skills" }
  ]
}
```

When the manifest already exists, setup preserves its other entries and backs it up before adding this path.

## Rules

Source rules live in `rules/<group>/<name>.mdc`, grouped by the language they cover (`general/` covers any). They are installed flat, so each filename is unique across groups. When installing a rule for a tool that does not load `.mdc` frontmatter:

1. Remove the YAML frontmatter block (`---` ... `---`).
2. Remove the `## Checks` section (from `## Checks` until the next `## ` heading or end of file) and trim surrounding blank lines.
3. If the frontmatter defines `globs`, prepend `Applies to files matching \`<glob>\`.` followed by a blank line (join list globs with `, `, each in backticks).
4. If the frontmatter defines `metadata.adapted-from*` or `metadata.inspired-by*`, append the credit lines at the end after a blank line:
   - `Adapted from <value> License: <upstream-license or license>.` (omit ` License: ...` when neither is present)
   - `Inspired by <value>`
5. End with a single trailing newline.

**Claude Code** loads a rule with a `paths` field only when it works with a matching file, so write each rendered rule to `~/.claude/rules/<name>.md` with one change: for a rule with `globs`, leave out the step 3 line and start the file with frontmatter that holds only `paths`, one quoted glob per item. `globs: "**/tests/**/*.py, **/test_*.py"` becomes:

```markdown
---
paths:
  - "**/tests/**/*.py"
  - "**/test_*.py"
---

<rendered rule>
```

A rule without `globs` gets no frontmatter and always loads. For **Cursor**, print the rendered rules with each rule's `description` as a heading for the user to paste into Cursor Settings → Rules → User Rules.

For **Codex** (`<codex>/AGENTS.md` or non-empty `<codex>/AGENTS.override.md`) and **Gemini CLI / Antigravity** (`~/.gemini/GEMINI.md`), join every rendered rule in `rules/**/*.mdc` sorted by filename with a blank line between rules, and wrap the block in markers:

```markdown
<!-- mstack:begin -->

<rendered rules separated by blank lines>

<!-- mstack:end -->
```
