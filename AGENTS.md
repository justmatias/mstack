# Agent instructions

Write in English. Keep rules, checks and test fixtures free of domain and business details.

For machine setup or updates, follow [.agents/skills/setup-mstack/SKILL.md](.agents/skills/setup-mstack/SKILL.md).

# CodeGraph

Before the first CodeGraph query in a Git worktree, check for `.codegraph` at that worktree's root. If it is missing, run `codegraph init --yes --local-only` from that root and wait for indexing to finish before querying.
