---
name: improve-codebase-architecture
description: "Find architectural friction in an existing codebase, present focused refactoring candidates in a visual report, and explore a selected candidate. Use when asked to improve codebase architecture or find architectural refactoring opportunities."
disable-model-invocation: true
license: MIT
metadata:
  adapted-from: "skills/engineering/improve-codebase-architecture in mattpocock/skills (https://github.com/mattpocock/skills/tree/1fffdf0c54d934d4cde43044cdf7477ec5284dfd/skills/engineering/improve-codebase-architecture). Thanks to Matt Pocock for the original."
  upstream-commit: "1fffdf0c54d934d4cde43044cdf7477ec5284dfd"
  upstream-license: "MIT, Copyright (c) 2026 Matt Pocock, https://github.com/mattpocock/skills/blob/1fffdf0c54d934d4cde43044cdf7477ec5284dfd/LICENSE"
---

# Improve codebase architecture

Find architectural friction in a codebase and identify refactors that make future changes easier. This workflow is exploratory: it helps select a problem before designing a solution. For a broad audit of engineering safeguards, use `codebase-audit`; for a defined change, use `architect`.

## 1. Explore

1. Set the scope from the user's direction. If they did not name an area, inspect recent history to find files and modules that recur, then broaden the scan if changes are scattered.
2. Read relevant architecture notes and module documentation before assessing an area. Treat existing decisions as constraints unless concrete friction justifies revisiting them.
3. Trace how the selected behavior crosses modules. Look for shallow modules whose interface is nearly as complex as their implementation, concepts that require navigating many small modules, tests that cannot exercise behavior through a stable interface, and dependencies that leak across module seams.
4. Apply the deletion test: if removing a module would concentrate complexity without simply moving it elsewhere, consider whether that module should be folded into its caller.
5. Ground each candidate in observed code and explain how the change improves locality, reduces the interface, or gives callers more leverage. Do not propose a design before the user chooses a candidate.

## 2. Present candidates visually

Write a self-contained HTML report in the operating system's temporary directory, using a unique name such as `architecture-review-<timestamp>.html`. Do not add the report to the repository. Open it when the environment supports opening local files; otherwise give the user its absolute path.

Keep the report concise and visual. Use inline CSS and SVG for diagrams, and Mermaid for graphs only when the report can render it without requiring an unavailable network dependency. Include:

- A short title and a recommendation strength: `Strong`, `Worth exploring`, or `Speculative`.
- The files involved and one sentence describing the architectural friction.
- A plain-language summary of the refactor and its likely effect on testability and module ownership.
- A before-and-after diagram that makes the proposed change understandable without a long explanation.
- An ADR or design-note conflict only when the candidate has enough evidence to justify reopening that decision.
- A top recommendation and one sentence explaining why it should be explored first.

Use generic architecture terms consistently: module, interface, implementation, depth, seam, adapter, leverage, and locality. Use the repository's own domain terms only when needed to identify the code being discussed. Avoid proposing interfaces at this stage.

After presenting the report, ask: "Which candidate would you like to explore?"

## 3. Explore the selected candidate

Use `grill-me` to settle the open decisions in dependency order. Look up facts in the repository rather than asking the user to supply them. Then use `architect` to sketch and compare possible shapes before implementation.

Update repository documentation only when the user settles a durable term or decision and the change belongs there. If the user rejects a candidate for a durable reason that future architecture reviews need, offer to record that decision in the repository's established architecture-decision format.
