---
name: agent-text-audit
description: "Audit repository instructions, rules, skills, and architecture or spec Markdown. Replace enforceable guidance with checks and use a blinded ablation to decide what agent-facing text to retain."
disable-model-invocation: true
---

# Audit agent-facing text

## Inventory and enforce

Pin the baseline commit. Enumerate tracked agent-facing docs, nested instructions, Cursor rules, skills and their references, and architecture and spec Markdown. Follow includes and identify any generated or installed copies. Record each path and byte size from the pinned Git blob. Record each claim by path and section with one disposition:

- Restates code or types. Cite the source and remove the duplicate.
- Mechanically enforceable. Cite the existing check or choose a compiler check, typed API, linter, or test.
- Requires judgment. Record the decision the text changes and keep the shortest candidate wording for evaluation.

Separate agent guidance from public documentation and product requirements in mixed-use files. Preserve their independent contracts and repair references to retired files. Add or tighten enforcement before removing the corresponding prose. Demonstrate that a representative violation fails and a valid case passes through the normal check entry point. Run the repository checks, then pin this shared executable baseline.

## Pre-register the experiment

Before running, save the baseline, text manifests, 1–2 representative real tasks per audit, identical task prompts, objective scoring rubric, held-out stress probes, worker and judge models, tool permissions, run budget, and exclusion criteria. Pick tasks with observable outputs that exercise the guidance under review. Specify the exact decision rule and tie handling. For example, on a ten-point rubric choose the smallest set unless a larger set improves its median by at least two points without introducing a critical regression. Declare how to aggregate scores across tasks and how to handle missing runs.

Make three clean condition commits from the same executable baseline. Verify the diff between them is limited to the registered text paths:

- A restores the full text from the initial baseline, before pruning.
- B exposes only domain facts and constraints agents need for the tasks.
- C exposes minimal root instructions and zero skills or extra agent docs.

Keep executable checks, dependencies and task inputs identical. Provide the same product requirements in all task prompts. Stage each replicate in a fresh isolated session and checkout with no prior task history, shared memory, installed copies of the audited guidance, or readable refs and artifacts from other conditions. Control automatic instruction injection and skill discovery as well as filesystem access. Hold worker model, tools and budgets fixed. Randomize run order and run three replicates per task per condition.

## Check exposure and grade blind

Capture the actual prompt or injection manifest, discovered skill descriptions, tool reads and command outputs. Record for each path whether it was injected, advertised, opened, or unobserved. Check for leaks through parent instructions, installed skills, Git history, generated copies, prompts, and shared state. Exclude and replace contaminated runs using the registered criteria. If the runner cannot establish isolation or exposure, report the limitation and withhold the prune verdict.

Assign random submission IDs and keep the condition key away from a separate judge model. Diff and build each submission against its own condition commit. Give the judge only the common task specification and rubric plus normalized diffs and built artifacts. Strip condition metadata, branch names, SHAs, agent notes, and identifying build paths. Check for treatment disclosures, including edits to tested text and quotations in artifacts. Apply the registered exclusion criteria if anonymizing a disclosure would hide substantive work. Apply the same held-out probes independently to every submission. Record judge scores and probe results before revealing the key.

## Apply the result

Report per-run scores, medians by task and condition, probe failures, exclusions, bytes retained, and docs or skills never opened. Distinguish text that was injected or advertised from text that was explicitly read. Cite concrete outputs where extra guidance helped or hurt. Draw conclusions at the condition level unless a targeted rerun isolates a particular file or claim.

Apply the registered rule to the tested manifests and remove losing agent-only text. Keep independent documentation obligations intact. Convert recurring, mechanically detectable failures into checks with failing-before and passing-after evidence. Re-run repository checks and publish the registration, scorecard, and exposure audit with the change.
