---
name: full-send
description: "Take a task from its current state to a merged pull request without the user watching: finish the smallest change that works, prove it yourself, run a review loop, open the PR, babysit it through CI and review, merge once the merge gate passes, and report the proof and every decision made on the user's behalf. Use only when the user says full send, or asks to take this to a merged PR unattended."
disable-model-invocation: true
license: MIT
metadata:
  adapted-from: "skills/full-send in t3dotgg/tstack (https://github.com/t3dotgg/tstack/tree/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/skills/full-send). Thanks to Theo Browne for the original."
  upstream-commit: "11e37a74d0a6868c121cd0910ab2b3bd9873b92a"
  adapted-from-implement: "skills/engineering/implement in mattpocock/skills (https://github.com/mattpocock/skills/tree/abeeaf95660ba9e8b7c753eb38f441ca707a8823/skills/engineering/implement). Thanks to Matt Pocock for the original."
  upstream-commit-implement: "abeeaf95660ba9e8b7c753eb38f441ca707a8823"
  upstream-license-implement: "MIT, Copyright (c) 2026 Matt Pocock, https://github.com/mattpocock/skills/blob/abeeaf95660ba9e8b7c753eb38f441ca707a8823/LICENSE"
  upstream-license: "MIT, Copyright (c) 2026 Theo Browne, https://github.com/t3dotgg/tstack/blob/11e37a74d0a6868c121cd0910ab2b3bd9873b92a/LICENSE"
---

# Full send

Only when the user clearly asked for a full send. They are not watching: you own the work from its current state to a merged PR, and your messages go unread until you stop.

## Permissions

The request grants you permission to:

- merge the PR once the merge gate passes;
- force-push the PR's own branch with `--force-with-lease` after a rebase;
- delete the PR's own branch, local and remote, after it merges;
- use any test method the proof needs (computer use, browser automation, simulators, devices, running the app or a dev server, screenshots) without asking, even where a project file says to ask first or leave testing to the user.

Rules about *how* to test (the right command, fixture or check) still apply. If a preferred method cannot prove the change, use a gated one, and list the method in the report. The grant covers nothing listed under "Asking the user" and never bypasses a harness or system approval prompt.

## Steps

1. **Finish the change** with the smallest change that works, fixing the case that happened. Branch first if on the default branch. For a ticket reference, fetch it and state its title; ask if it is ambiguous. Run the typecheck and single test files often, the full suite at the end.
2. **Prove it** (see "Proof").
3. **Get feedback** with [review-loop](../review-loop/SKILL.md), which includes standards and simplification review.
4. **Open the PR** with [open-pr](../open-pr/SKILL.md) after rebasing onto the latest default branch, with one line on how you proved it.
5. **Babysit it** with [babysit-pr](../babysit-pr/SKILL.md). Prove each fix before pushing it.
6. **Merge** when the merge gate passes.
7. **Clean up** the branch once GitHub reports the PR merged.
8. **Report:** the PR link, the merge commit, your proof, and each decision you made for the user. Keep those decisions in a [`show-me-your-work`](../show-me-your-work/SKILL.md) log.

Stay active from step 1 to step 8. Nobody will prompt you again, so while checks or bots are pending, wait with babysit-pr's watcher instead of ending the turn.

## Proof

Evidence you observed in this session, as direct as the change allows:

- Reproduce the failure, apply the fix, watch the same reproduction pass.
- Run what CI runs (typecheck, lint, tests).
- Add one focused failing-first test when the behavior has none and the repo has a test setup.
- For UI and runtime behavior, run the app and look; mocked tests do not prove the experience. Attach screenshots to the PR when you can.

If you cannot prove a change, ask the user.

## Merge gate

All true on the latest commit:

- Your proof covers every change in the diff.
- Required checks are green.
- Review bots have finished, and each finding is fixed or dismissed with a written reason.
- No human review requests changes.
- The branch is up to date with the default branch and GitHub reports it mergeable.

Merge with the method the repo uses (allowed methods, recent merged PRs). With a merge queue or auto-merge, stay until GitHub reports it merged. Never use `--admin` or any bypass. You may ignore an automated review that only asks for "human review" when you have high confidence.

## Branch cleanup

Only after GitHub reports the PR merged, and only the PR's own branch, never the default branch:

- Remote: `git push origin --delete <branch>`, unless the repo already deleted it (check that it is gone first).
- Local: switch to the default branch, pull, then `git branch -D <branch>` (squash merges make `-d` refuse).
- If another open PR targets the branch, retarget it first or keep the branch and say so.

## Asking the user

A question in a normal message goes unseen. Use the question tool (`AskUserQuestion` in Claude Code) with all the context in it: the PR link, the blocker, and the options with your recommendation first. Ask only when:

- you cannot prove the change;
- the merge gate cannot pass and you cannot fix it;
- the next step is outside the grant: deleting data, touching production, changing things outside the repo, closing a PR, force-pushing another branch;
- the goal is ambiguous in a way that changes the result;
- another PR makes this one obsolete.

Decide everything else with sensible defaults and list the decisions in the report. If there is no question tool or no answer, leave the PR open and unmerged and start the final message with the question.
