# Splitting a source

Do not split when a piece would not work or could not be proven without the next one. Each piece is a thin end-to-end slice, not a layer, with any refactor that makes the rest easier first.

The exception is one mechanical change across the whole codebase, such as a rename. Split it as expand, migrate, contract: add the new form beside the old one, move the callers in batches that each stay green, then delete the old form.

Show one table: piece, its criteria, what it depends on. Every criterion of the source lands in exactly one piece. Ask for approval, in both modes, recommending one GitHub issue per piece. Once approved:

1. Create the issues in dependency order, writing and verifying each body as in step 4 of [to-issues](../../to-issues/SKILL.md), but with the piece's goal and criteria and a link to the source. When the source is an issue, make each one its sub-issue, and record what blocks it with GitHub's own blocked-by links, or in the body where those are unavailable. Reuse an open issue that already covers a piece. Leave the source issue or spec file as it is.
2. Ship only the first piece. Its PR closes its own issue, never the source issue.
3. List the remaining issues in the report, with the `ship` command for the next one.

If the user wants the split without issues, put the remaining pieces in the report instead. If the need for a split only shows while building, stop adding to the diff and propose it then.
