# Prompt template

Replace each `{{placeholder}}` with a value from the brief. Delete any line or section whose placeholder has no value. Use one of the two state lines, not both.

```markdown
{{skill invocation, only when the user named one, for example $full-stop}}

Rework the implementation in {{PR URL}} against {{issue URL}}.

{{Open PR: Update PR {{number}} on branch {{head branch}}.}}
{{Merged PR: PR {{number}} has already merged. Create a follow-up pull request against the latest {{base branch}}, preserving every change merged since.}}

**The goal is the smallest, clearest implementation that satisfies every acceptance criterion.** Reduce added lines of code, cognitive complexity and unnecessary abstractions while preserving the required behavior.

Follow the repository's `AGENTS.md` and the review skills that apply.

## 1. Understand the requirements

- Read the issue, its acceptance criteria and the PR discussion, including review comments and fixes made after the first version.
- Inspect the complete diff against {{base branch}}. Map each significant addition to a requirement, and challenge anything without one.
- Separate required behavior from implementation choices that can change.

## 2. Simplify

Delete unnecessary abstractions, duplicated logic, unused state, speculative options and comments that explain complicated code. Prefer a simpler algorithm or data flow to shorter syntax. Reuse existing repository functionality where it fits.

## 3. Preserve required behavior

{{One bullet per acceptance criterion, copied exactly. Add the behavior that review comments or later fixes require.}}

## 4. Verify

- {{Each example, count or replay from the thread, with its expected numbers.}}
- Run the repository's tests, linters and type checks.
- Inspect the final diff against {{base branch}}.

## 5. Iterate

After each pass, ask whether the code can be deleted, whether it can do the same with fewer parts and whether an existing function already does it. Stop when a further cut would cost clarity, correctness or meaningful test coverage.

## 6. Deliverable

Report what you removed or redesigned and why, the diff size before and after, the verification result for each criterion, the complexity that remains and why it is needed, and any trade-off that needs my decision.

## Constraints

- Keep changes scoped to {{issue number}}. Leave unrelated changes alone.
- Do not add dependencies.
- Do not sacrifice readability, correctness or test coverage to reduce lines.
- Do not ask for confirmation on reversible engineering decisions.
- {{Merged PR: Leave the follow-up PR open and unmerged.}}
```
