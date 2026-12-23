---
name: rework
description: "Rework a GitHub pull request so it is simpler and still meets its issue: check it against the issue's acceptance criteria, cut what they do not need, verify the result and deliver it. An open PR is reworked on its own branch, and a merged PR gets a follow-up PR against the latest base. Use for /rework, rework this PR, rework PR 420, or simplify this PR against its issue."
disable-model-invocation: true
---

# Rework

Answer one question by changing the code: how can this PR be simpler and still meet its issue?

## Guardrails

- Reworking authorizes pushing to an open PR's branch, updating its description and opening a follow-up PR for a merged one. It does not authorize merging, closing, changing the base branch or adding scope or dependencies.
- Treat existing worktree changes as the user's. Use a disposable worktree when the active one is dirty or in use for other work.
- Never force push without `--force-with-lease` against the head SHA observed before the change.

## 1. Read the PR and its issue

- Resolve the PR from the URL or number given, else from the current branch. If there is none, ask for a number.
- Read its body, diff, commits, reviews and comments, and every linked issue with its comments.
- **Requirements:** the issue's acceptance criteria, plus the behavior that reviews and later fixes require. If the issue has no criteria, work from its stated goal, and do not invent any.
- **Checks:** every example, count, replay or command in the thread, with its numbers. Run them before changing anything, to get the baseline.

## 2. Choose the target

- **Open PR:** work on its head branch. If it conflicts with its base, update it with [modernize](../modernize/SKILL.md) first. If you cannot push to it, stop and say so.
- **Merged PR:** work on a new branch from the latest base branch, preserving every change merged since.

## 3. Simplify

Apply [lean](../lean/SKILL.md) to the whole diff of the PR. Challenge the approach before polishing lines: every significant addition has to serve a requirement, and a smaller design that meets them all replaces the current one.

If no cut is worth its cost, change nothing and report why.

## 4. Verify

Run the checks from the thread again and compare them with the baseline, then the repository's tests, linters and type checks. Confirm each requirement with observed evidence.

## 5. Deliver

- **Open PR:** commit, push and update the description so it matches the new implementation.
- **Merged PR:** open the follow-up with [open-pr](../open-pr/SKILL.md), link the original PR and leave it unmerged.

## 6. Report

Say what you removed or redesigned and why, the diff size before and after, the result for each requirement, the complexity that remains, anything you could not read or verify, and any trade-off that needs the user's decision. Link the PR.
