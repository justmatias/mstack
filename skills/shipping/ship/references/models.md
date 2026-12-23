# Working with the models

Pass `model` and `effort` on each `Agent` call. Use the aliases, which follow new releases, and never a versioned id. This skill's frontmatter sets the lead only for the turn that invoked it: if a later turn runs on a weaker model, say so once and suggest `/model opus`.

- **Explorer:** ask it for `file:line` pointers, not conclusions. The lead reads the lines a decision rests on. Skip it when one or two reads answer the question.
- **Builder:** one at a time. Give it the approved brief, the sketch, the explorer's pointers and the repository's verify commands, and point it at steps 2 to 4 of "Build". Continue the same one for fixes, so it keeps its context. It reports an open decision instead of making it. The lead reads its diff and does not trust its summary.
- **When the builder fails the same check twice,** the lead takes over that part, starting from the assumption both attempts shared.

In another harness, map the roles to its strongest, cheapest and mid-tier models. Where it has no subagents, do the work in this conversation, but still get the review from a fresh context.
