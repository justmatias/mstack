# Agent text audit results

## Baseline checks

- `uv run poe lint-rules`: passed. Rulepack ran 20 rule tests, the repository scan, invalid fixtures and pack validation. Mstack guards passed: 10 rules covered, 34 skills valid, and all 20 rules tested. The advisory scan reported existing keyword-only parameter review warnings.
- `uv run poe test`: passed, 177 passed and 3 skipped.

## Final artifact verification

- `uv run poe lint-rules`: passed with the same repository guard results.
- `uv run poe test`: passed, 180 passed and 3 skipped. The three additional passing cases are the new audit files discovered by `command_reference_file` in `tests/conftest.py`, which scans `docs/` recursively. `uv run pytest --collect-only -q` confirmed 183 total collected tests.
- `git diff --check`: passed.

## Inventory and claim disposition

The pinned blob inventory is `manifest.tsv`. The repository has 34 skills, one subagent definition, and a root instruction file that includes its setup skill by reference. `CLAUDE.md` imports `AGENTS.md`. Skill references are tracked beside their parent skills; setup content is duplicated into `.agents/skills/setup-mstack/` as an installed copy. The inventory also includes public docs that link to these assets.

The root instruction has two claims: English prose is an editorial constraint requiring judgment; following the setup skill is a navigation instruction to an operational procedure. `CLAUDE.md` only includes the root instructions and is mechanically redundant, but is a loader contract and is not removed absent a tested condition result. The subagent definition and skill documents primarily direct workflow choices and actions, so they require judgment. The manifest records file-level triage, not an exhaustive claim-by-claim audit; each rule-to-check link and every skill section remains to be classified. The skills audit's own procedures and linked references are not candidates for self-pruning.

The experiment registration specifies the task prompts, rubric, probes, worker model, tools, budget, exclusions, aggregation, and decision rule. The required isolation and exposure controls are unavailable in this runner, so there are no A/B/C runs, scores, probe results, exclusions, blinded judgments, or retained-byte totals. Do not use condition-level conclusions to remove text.

## Exposure audit

| Path group | Injected | Advertised | Explicitly opened | Status |
| --- | --- | --- | --- | --- |
| User-provided root `AGENTS.md` | Yes, supplied in the conversation | Unknown | Yes, conversation context | Observed, but not an isolated condition |
| `skills/toolkit/agent-text-audit/SKILL.md` | User supplied it | Yes, named by the user | Yes | Observed |
| Other repository skills and references | Unknown | Unknown | Some paths surfaced by repository searches; no complete per-path read log is available | Incomplete exposure evidence |
| Installed copies outside the worktree, system instructions, and other shared state | Unknown | Unknown | Not attestable | Isolation not established |

The current runner does not expose a complete prompt/injection manifest, skill discovery log, or blinded separate judge. No replicates are claimed. Because those controls are a prerequisite in the registered protocol, the prune verdict is withheld and no agent-only text is deleted.

## Conclusion

The baseline executable checks pass. This is an inventory and feasibility audit, not a successful ablation. To complete the experiment, use a runner that provides isolated clean sessions and checkouts, controllable instruction and skill injection, exposure logs, and an independent blinded judge. Preserve the registered tasks and decision rule unless preregistering a revised protocol before running.
