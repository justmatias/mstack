# Reflect: what to keep, and the output format

## Kinds of coding convention

| Kind | Means | Ends up as |
| --- | --- | --- |
| **pattern** | A concrete construct one simple ast-grep rule can deny from the file alone, with no false positives | Ast-grep check or existing linter |
| **architecture** | A dependency between modules one import-linter contract can deny | Import-linter contract |
| **advisory** | A reliable local signal that warrants a specific question and can run without blocking | Ast-grep warning |
| **judgment** | A convention requiring judgment without a useful, non-blocking warning | Prose rule with `enforcement: llm-review` |
| **borderline** | The reliability or review value of a possible check is unclear | Viable options prepared; the user picks |

For pattern and architecture, name the generic construct to match ("a call to `datetime.now()` with no `tz` argument"), never a domain identifier.

## Criteria for every finding

- **Durable:** still true in six months, once paths, SHAs, versions and code shapes have changed.
- **Specific:** broad enough to apply across tasks, precise enough that a future agent recognizes when to use it. Reject platitudes ("write good code") and one-off facts ("this skill has 175 tokens").
- **Decision-changing:** a future agent does something different because of it, not just reads more text.
- **Checked when possible:** a finding a lint or contract could enforce becomes a `rule:` row with its kind, never Backlog. A check that fully expresses a convention stands alone. Link an error from any related prose that still requires judgment.
- **Existing rule first:** edit the related `.mdc` rather than adding a duplicate. A finding that contradicts an existing rule is a `conflict` row with both side by side; never resolve it yourself.
- **Existing skill first:** a skill edit routes only to a skill the session used. A skill that should have fired but did not gets `tune description:`. A new skill only when no existing one is a real home and the pattern recurs.
- **Not already covered:** read the target skill or rule first. If it already says this clearly, reject as `already-covered`; if it says it weakly or where it is easy to miss, propose a wording or placement change instead of a duplicate.

## Output

No preamble. One sentence per cell.

### Accepted

| Problem | Proposal | Routing | Kind |
| --- | --- | --- | --- |
| A coding convention from the chat | Check, prose, or both for the generic convention | `rule: <path or check id>` or `new: <name>` | pattern / architecture / advisory / judgment / borderline |
| A finding that contradicts an existing rule | `conflict:` existing rule (path:line) vs the proposed one | `rule: <path>` | kind |
| A failure mode in a skill the session used | The change to that skill's body | Skill path and section | - |
| A skill that existed but did not trigger | Tune its description so it fires next time | `tune description: <skill path>` | - |
| A new pattern with no existing home | Draft a new skill | `new skill: <kebab-name>` | - |

### Rejected

One line each: the principle, and the reason (`durability`, `specificity`, `decision-changing`, `duplicate`, `already-covered`, `skill-not-used` or `domain`).

### Backlog

Conventions that need a large architecture change before adoption: the generic pattern, where it was hit (message index), and the suggested mechanism.

<!-- Adapted from pstack/reflect (MIT). Attribution in the reflect SKILL.md frontmatter. -->
