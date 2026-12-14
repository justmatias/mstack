---
name: takeover
description: "Take over existing work: finish a pull request, branch or agent thread you did not start toward its original goal, keeping the original contributors' credit and verifying the result yourself. Use for /takeover, take over this PR, take over this branch, take over this thread, or when another agent's unfinished work needs to be completed."
disable-model-invocation: true
license: MIT
metadata:
  adapted-from: "skills/takeover in t3dotgg/tstack (https://github.com/t3dotgg/tstack/tree/1b7c50ecfdd85154180fa0282a75a7f635ea451e/skills/takeover). Thanks to Theo Browne for the original."
  upstream-commit: "1b7c50ecfdd85154180fa0282a75a7f635ea451e"
  upstream-license: "MIT, Copyright (c) 2026 Theo Browne, https://github.com/t3dotgg/tstack/blob/1b7c50ecfdd85154180fa0282a75a7f635ea451e/LICENSE"
---

# Takeover

Take responsibility for finishing the original goal while preserving the original contributors' credit. Do not defend an implementation just because another agent already built it.

Read the source PR, branch, or thread, including review findings and the user's later corrections. Resolve the handoff to the actual code and current head, and account for uncommitted work. Treat the handoff as context, not proof.

For a replacement PR, import the original commits onto a new branch and add your fixes separately. Honor an explicitly requested in-place or stacked continuation instead. Do not overwrite unrelated work or change the original PR without authorization.

Preserve Git authorship and existing co-author trailers. Credit the original contributors in the PR description and link the original PR when there is one. If the work will be squashed, preserve human author and co-author credit in the merge commit too, using verified identities rather than guessed emails. Model attribution is not a substitute for contributor credit.

Use [modernize](../modernize/SKILL.md) to update the continuation against its intended base and current architecture. Rework what is necessary to finish the same goal, not unrelated features. Simplify the implementation without dropping intended behavior or surfaces. Recheck the source PR too: it may have improved while you were working.

Independently verify the original failure and realistic workflows, following repository guidance and permissions. Green mocked tests do not prove the user experience works. State what remains unverified.

When the requested finish includes a PR, use [open-pr](../open-pr/SKILL.md) to file or update it, then [babysit-pr](../babysit-pr/SKILL.md) rather than stopping at creation. Use [leave-pr-comments](../leave-pr-comments/SKILL.md) for replies. Merge the original PR only when authorized.

Once a replacement PR is ready to merge or has merged, recheck the original. Leave it open if the replacement misses any of its work. If the original is still open and fully superseded, ask for permission to comment and close unless already authorized. Only with permission, use [leave-pr-comments](../leave-pr-comments/SKILL.md) to thank the contributors and link the replacement, then close the original as superseded. On retry, reuse an existing handoff comment.

Report what you inherited, what you changed, how you verified it, how credit was preserved, the status of the original PR, and any remaining decision.
