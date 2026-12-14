# Agent assets

`setup-mstack` installs files from the checkout. Each asset is a separate file, and folder README files are not installed.

## Agents

Put one Markdown file per agent in `agents/<name>.md`. Include frontmatter with `name` matching the filename and a `description` that tells the main agent when to use it. Optional Claude Code fields include `tools` and `model`.

The setup skill installs agents for Claude Code, Cursor or Antigravity (`~/.gemini/config/agents/`, unchanged). Cursor can use Claude Code's agents when both tools share a home. Codex agents use TOML and are converted during setup.
