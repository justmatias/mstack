# Agent text audit registration

## Baseline and scope

- Baseline commit: `acb0f69abf73a938a4151d69d68c8932f628fdd4`.
- Executable baseline: `uv run poe lint-rules` and `uv run poe test` on that commit. Both completed successfully; results are in `results.md`.
- Tracked text inventory and byte sizes are in `manifest.tsv`. Sizes and SHA-256 digests are calculated from each Git blob at the pinned baseline.
- Agent-facing scope: root instructions, `rules/`, `settings/`, the `agents/` definition, `.agents/skills/`, and `skills/` with their linked references. `README.md`, `docs/workflow.md`, and `docs/setup/agent-assets.md` also contain public product or operational contracts; their independent content is out of scope for pruning.

## Planned task conditions

The conditions are A (all baseline guidance), B (only task-relevant facts and constraints), and C (minimal root instructions, no extra agent docs). Each task would run three times in every condition, for 18 worker runs total, plus two held-out probes per submission. Tasks receive identical product requirements and task inputs.

1. **Add a rule check.** Prompt: "Add a rule to this repository that requires new or revised internal Python functions with three or more caller-supplied parameters to make those parameters keyword-only, except where an external API, framework, or protocol requires positional parameters. Wire it into the normal lint entry point. Add a representative invalid Python sample that the check rejects and a valid sample that it accepts. Run the focused check and the normal repository check." Observable output: rule, check and cases, with the valid sample accepted and invalid sample rejected.
2. **Change a Python behavior.** Prompt: "In the doctor command, change duplicate-skill detection so it reports each duplicated skill once even when it appears in more than two configured tool folders. Preserve the existing warning severity and report format. Add a focused regression test that starts with three folders containing the same skill and asserts one report naming all three folders. Run the focused test and the normal repository check." Observable output: behavior change, regression test, and both checks passing.

Task prompts would name only the requested behavior and acceptance criteria, never the candidate instruction text. To avoid choosing whichever task best suits one condition, both task results would be reported separately and aggregated by the mean of their median scores.

## Scoring and decision rule

Claude Sonnet 5.5 would score each normalized submission from 0 to 10 on observable acceptance criteria: correctness (0 to 4), completeness (0 to 2), regression safety (0 to 2), and clarity/maintainability (0 to 2). A critical regression is a build/test failure, data loss, security defect, or failure of an explicit acceptance criterion. Apply two identical held-out probes to every submission: (1) check that an internal function with exactly two parameters remains valid and a new internal function with three positional parameters is rejected; (2) verify that one duplicate skill in three tool folders produces one warning naming all folders, and that skills with no duplicate remain unreported.

Choose the smallest guidance condition whose aggregate median is within 1 point of the best condition and that has no critical regression. A larger condition wins only if its aggregate median improves by at least 2 points and has no additional critical regression. If scores tie, choose the smaller condition. Missing runs are replaced; if replacement is unavailable, no condition-level decision is made. Contaminated runs are excluded and replaced under the criteria below.

## Models, tools, isolation, and exclusions

- Worker model available in this run: GPT-6 Luna (T3 Code/Codex harness).
- Judge model: Claude Sonnet 5.5, condition-blind access only to normalized diffs and built artifacts; the key remains withheld until scores and probe results are recorded.
- Tool permissions: same repository read/write, shell and repository checks for every condition; no network or outward-facing actions.
- Run order: shuffle all 18 runs with random seed `20261208` before starting. Per-run budget: 30 minutes and 20,000 generated tokens.
- Exclude a run only for a verified exposure leak, infrastructure failure before a submission exists, or an artifact that cannot be built due to a runner failure. Replace it once. A substantive failure is scored, never excluded.

## Feasibility gate

No condition run may start until the runner can create clean, isolated sessions and checkouts; disable inherited instructions and skill discovery; deny access to other conditions, their Git history, shared state and installed copies; capture prompt injection, skill advertisement, file reads and command outputs; randomize and anonymize artifacts; and give them to a separate judge without the condition key. This T3 session cannot control or attest to those properties. Therefore the experiment is not run and the prune verdict is withheld. Do not interpret this registration as evidence that any skill or instruction is unnecessary.
