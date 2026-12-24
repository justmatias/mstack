# Harnesses

Use what your harness has. The steps, the gate and the report stay the same everywhere.

## Models

| Role | Claude Code | Other harnesses |
| --- | --- | --- |
| Lead, Reviewer | `opus`, medium | The strongest model it offers |
| Explorer | `haiku`, medium | The cheapest model that can search code |
| Builder | `sonnet`, medium | A mid-tier coding model |

Use aliases that follow new releases, never a versioned id. These are the recommendations to offer; the user's pick wins. The lead is the model of this session: if it is weaker than the table says, say so once and continue.

## Asking for the models

| Harness | Prompt with |
| --- | --- |
| Claude Code | One `AskUserQuestion` call with three questions |
| Others | Their own question or picker tool; a message only when there is none |

Offer only models the harness can start a subagent with.

## Working with subagents

- **Explorer:** ask it for `file:line` pointers, not conclusions. The lead reads the lines a decision rests on. Skip it when one or two reads answer the question.
- **Builder:** one at a time. Give it the approved brief, the sketch, the explorer's pointers and the repository's verify commands, and point it at steps 2 to 4 of "Build". Continue the same one for fixes, so it keeps its context. It reports an open decision instead of making it. The lead reads its diff and does not trust its summary.
- **When the builder fails the same check twice,** the lead takes over that part, starting from the assumption both attempts shared.

## When something is missing

| Missing | Do instead |
| --- | --- |
| Subagents | Explore and build in this conversation |
| A choice of model | Use the session's model for every role |
| Any way to get a fresh context for the review (subagent, another agent's CLI, a new session) | Keep the PR a draft and report it as not independently reviewed |
| A question tool | End the turn with the question and your recommendation |
| A PR watcher | `gh pr checks <n> --watch`, as [babysit-pr](../../babysit-pr/SKILL.md) describes |
| Slash commands or skill loading | Read `ship/SKILL.md` and follow it; read each linked skill when its step starts |
