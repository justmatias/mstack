# Practices, not domain

These skills run in work repos. Extract coding practices only, never domain or business information.

| May be extracted (practices) | Never extracted (domain) |
| --- | --- |
| Language constructs, libraries and frameworks (`@dataclass`, `requests`, `print`) | Business entities and names (classes, functions, modules, tables or fields named after the domain) |
| Patterns and anti-patterns (swallowed exceptions, verbose constructors) | Business rules, flows, calculations, thresholds or concrete values |
| Architecture in generic terms (`domain` does not import `infra`) | Names of clients, products, projects or teams |
| Naming, error-handling, logging and testing conventions | URLs, hosts, endpoints, emails, credentials or internal identifiers |
| Generic folder structure (`src/`, `tests/`, `domain/`) | Repo code snippets copied verbatim, data, or ticket contents |

Operating rules:

1. **Abstract before writing.** Rewrite every learning or mistake class as a generic practice. If it cannot be expressed without the domain, drop it and report it as `dropped: domain-dependent`.
2. **Synthetic tests.** Test cases, including the "real past mistake", are minimal snippets with generic names (`Foo`, `Item`, `User`, `do_work`). Keep the *structure* of the mistake, never its content.
3. **Generic patterns.** YAML rules never match domain identifiers. `files`/`ignores` of repo rules use only structural folders (`**/domain/**`), never business-named modules. Personal rules contain no repo paths at all.
4. **Evidence by reference.** Justify a rule with a commit sha, a PR number or a transcript message index. Never copy their content. Reviewer subagents may read the repo and transcripts, but return only abstracted findings.
5. **Verification.** Before proposing anything you generated, reread it for the analyzed repo's identifiers, URLs, hosts and emails (see `authoring-a-check.md`), and rewrite or drop each one.
6. **Transparency.** Your reply lists what was abstracted and what was dropped as domain-dependent.
