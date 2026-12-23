---
name: codebase-audit
description: "Audit a codebase's structure, static analysis, and behavioral testing to find concrete ways to make correct changes easier and defects harder to introduce. Use when asked for a code quality, engineering safeguards, or test strategy audit; do not use for ordinary implementation or debugging."
---

# Codebase Audit

Assess how well the repository makes sound changes easy and catches defects before they reach users. Return evidence-based recommendations; an audit does not authorize implementation.

## Audit the three layers

1. **Codebase shape:** Examine types and models that prevent invalid states, validation at system boundaries, module cohesion and boundaries, and opportunities to remove dead code or obsolete APIs. Identify broad migrations that should use syntax-aware codemods rather than text replacement.
2. **Static analysis:** Inspect type-checking, lint, formatting, architecture and import-boundary checks, dependency rules, and unused-code or export detection. Assess what they actually cover and whether configuration or suppressions weaken them.
3. **Behavioral testing:** Inspect coverage at important integration and end-to-end boundaries. Consider snapshots or golden tests, property-based testing, fuzzing, model-based and differential testing, contract tests, and mutation testing where they address a demonstrated risk. Do not recommend more unit tests by default.

## Workflow

1. Establish the scope from the request. If none is given, audit the repository broadly.
2. Spawn the `codebase-auditor` subagent from `agents/codebase-auditor.md` with the scope and relevant repository instructions. Ask it for a read-only audit and an evidence-based report.
3. Check its findings against the cited repository evidence. Remove unsupported claims, merge duplicates, and keep recommendations proportional to likely impact and recurrence. Do not turn the report into an implementation plan unless the user asks for one.
4. If the subagent is unavailable, perform the same audit directly using its instructions.

Do not modify files or add or run tests as part of an audit. If the user separately requests implementation or verification, handle that as a follow-up task.

## Report

Start with a concise assessment of the strongest and weakest safeguards. List prioritized findings, each with:

- **Finding:** the concrete gap or risk.
- **Evidence:** repository paths and relevant details.
- **Impact:** what can go wrong and how often the gap may matter.
- **Recommendation:** the smallest useful improvement, including a specific technique only when justified.
- **Verification:** how a future change could demonstrate the improvement.

Close with the three highest-value next actions and briefly note the areas reviewed where no actionable gap was found. Do not claim a safeguard is effective based only on its presence in configuration. State what remains unknown when repository evidence cannot establish effectiveness, and avoid generic best practices or tool recommendations without a demonstrated need.
