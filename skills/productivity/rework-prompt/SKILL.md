---
name: rework-prompt
description: "Write a ready-to-run prompt that tells an agent how to rework a GitHub pull request: check its implementation against the linked issue's acceptance criteria, simplify it, verify the result, and deliver it. The prompt carries the requirements, the verification numbers from the thread and the constraints, so the agent never has to reread the thread. An open PR is reworked on its own branch, and a merged PR gets a follow-up PR against the latest main. Use for /rework-prompt, write a rework prompt for this PR, generate the simplify prompt for PR 420, or turn this PR into a prompt that another agent can run."
---

# Rework prompt

Turn a pull request that needs rework into one prompt that another agent can run unattended. The prompt is self-contained: it names the PR and its issue, states the acceptance criteria, lists the verification the thread defines and sets the limits. This skill writes the prompt. It does not run it, and it does not edit the PR or the issue.

## 1. Resolve the PR

- A PR URL or number: `gh pr view <n>`.
- No target: the PR for the current branch, from `gh pr view --json number,url`. If there is none, ask for a number.

## 2. Gather the source

- `gh pr view <n> --json number,title,body,state,mergedAt,mergeCommit,baseRefName,headRefName,url,closingIssuesReferences,comments,reviews`
- `gh pr diff <n> --stat`, to size the change.
- The linked issue: the PR's `closingIssuesReferences`, or the issue number named in its body. Read it with `gh issue view <n> --json title,body,comments,url`.
- For a merged PR, list later commits on `main` that touch the same files: `git log --oneline <mergeCommit.oid>..origin/main -- <files>`. The prompt must preserve them.

Read the reviews and comments for decisions and for fixes made after the first version. Those fixes are requirements too.

## 3. Choose the target

- **Open PR:** the prompt reworks the PR's head branch and updates the PR.
- **Merged PR:** the prompt opens a follow-up PR against the latest `main`. The prompt says the original PR already merged.

Say in the reply which target you chose.

## 4. Build the brief

- **Requirements:** the issue's acceptance criteria, copied exactly as a checklist. If the issue has none, say so in the reply, and do not invent criteria.
- **Change under review:** the PR title, its approach and its diff stat.
- **Verification:** every example, count, replay or command in the thread, with its numbers. These become the before-and-after checks.
- **Constraints:** the rules in the repository's `AGENTS.md` or contributing guide that bear on the change. Add the user's own preferences only when the user names them.

## 5. Write the prompt

Fill [references/prompt-template.md](references/prompt-template.md) from the brief. Remove any section that has no content, so the prompt has no empty headings.

- Quote numbers, file names and criteria exactly.
- Put a skill invocation on the first line (for example `$full-stop`) only when the user names one.
- Leave out secrets and any detail the PR and issue do not already state.

## 6. Reply

Print the finished prompt in a fenced markdown block. Then list:

- The target you chose and why.
- The acceptance criteria you found, or that the issue has none.
- Anything you could not read, such as a comment you could not access or a missing verification example.

Do not save the prompt to a file unless the user asks.
