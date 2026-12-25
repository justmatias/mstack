# Status labels

One label on the source issue shows where its run stands.

| Label | Set when | Color | Description |
| --- | --- | --- | --- |
| `status: building` | the source has been read, and again each time work resumes | `1d76db` | ship is working on it |
| `status: needs you` | the run waits for something the user can do: an answer, an approval or work that clears a blocker | `d93f0b` | ship is waiting for you |
| `status: blocked` | the run waits for something neither the user nor the agent can do, such as a release of a dependency or another person's review | `6e7781` | ship is waiting on someone or something else |
| `status: ready` | the PR is handed off as ready to merge | `0e8a16` | the pull request is ready to merge |

If the user or the agent can clear a blocker, even with extra work such as a workaround the user would accept, it is not `status: blocked`. Say in the report what the run is blocked on.

## When to leave them out

Labels apply only when the source is an issue in a repository the user administers, their own or an organization's. Check once, before the first label:

```sh
gh repo view <owner>/<repo> --json viewerPermission --jq .viewerPermission
```

Leave them out when the answer is not `ADMIN`, or when a `## Ship` section, in the repository's `AGENTS.md` or `CLAUDE.md` or in the user's global instructions, has `- skip: labels`. Leave them out too when any label command fails, and do not retry. A label never stops or delays the run: say in one line of the report why there is none.

## Setting one

1. Read the repository's labels with `gh label list --search status:` and create only the missing ones from the table, with `gh label create`. Never edit or delete a label that exists, whatever its color or description.
2. Keep one status at a time: `gh issue edit <n> --add-label "<new>" --remove-label "<the other status label it has>"`.

A closed issue keeps its last label. After a split, only the issue being shipped gets one.
