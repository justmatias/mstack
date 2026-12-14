import json
from itertools import combinations
from pathlib import Path

from pydantic import Field

from mstack.doctor.model import REPAIR_FIX, Context, Result, StrictModel
from mstack.doctor.targets import selected_tools, skill_folders, skill_names
from mstack.guards.check_skills import check_skills


def missing_results(context: Context, folder: Path) -> list[Result]:
    if context.checkout is None:
        return []
    names = skill_names(context.checkout)
    missing = [name for name in names if not (folder / name / "SKILL.md").is_file()]
    if missing:
        return [
            Result(
                group="skills",
                check="installed",
                status="error",
                detail=f"not installed in {folder}: {', '.join(missing)}",
                fix=REPAIR_FIX,
            )
        ]
    return [
        Result(
            group="skills",
            check="installed",
            status="ok",
            detail=f"{len(names)} mstack skills in {folder}",
        )
    ]


def validation_results(folder: Path) -> list[Result]:
    if not folder.is_dir():
        return []
    report = check_skills([folder], profile="generic")
    errors = [issue for issue in report["issues"] if issue["severity"] == "error"]
    if not errors:
        return [
            Result(
                group="skills",
                check="valid",
                status="ok",
                detail=f"{len(report['skills'])} skills pass skills-check --profile generic",
            )
        ]
    return [
        Result(
            group="skills",
            check="valid",
            status="error",
            detail=f"{issue['file']}: [{issue['check']}] {issue['detail']}",
            fix=f"mstack skills-check {folder} --profile generic",
        )
        for issue in errors
    ]


def discovery_results(context: Context) -> list[Result]:
    if "gemini" not in selected_tools(context.tool):
        return []

    manifest = context.home / ".gemini" / "config" / "skills.json"
    shared_skills = context.home / ".agents" / "skills"
    if manifest.is_file():
        try:
            configuration = json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return [
                Result(
                    group="skills",
                    check="discovery",
                    status="error",
                    detail=f"could not read Antigravity skill manifest {manifest}",
                    fix="review the manifest and add ~/.agents/skills to its entries",
                )
            ]
        entries = (
            configuration.get("entries", []) if isinstance(configuration, dict) else []
        )
        if isinstance(entries, list) and any(
            isinstance(entry, dict)
            and isinstance(entry.get("path"), str)
            and resolve_manifest_path(
                path=entry["path"],
                home=context.home,
                manifest_folder=manifest.parent,
            )
            == shared_skills.resolve()
            for entry in entries
        ):
            return [
                Result(
                    group="skills",
                    check="discovery",
                    status="ok",
                    detail=f"Antigravity discovers shared skills through {manifest}",
                )
            ]

    return [
        Result(
            group="skills",
            check="discovery",
            status="error",
            detail=f"{shared_skills} is not registered in {manifest}",
            fix=REPAIR_FIX,
        )
    ]


def resolve_manifest_path(*, path: str, home: Path, manifest_folder: Path) -> Path:
    if path == "~":
        return home.resolve()
    if path.startswith(("~/", "~\\")):
        return (home / path[2:]).resolve()
    resolved = Path(path)
    if not resolved.is_absolute():
        resolved = manifest_folder / resolved
    return resolved.resolve()


class LoadedSkillFolders(StrictModel):
    tool: str = Field(description="The doctor target that selects this surface.")
    effect: str = Field(description="What a second copy of a skill does there.")
    parents: tuple[str, ...] = Field(
        description="Folders under the home whose skills/ this surface loads."
    )


# https://cursor.com/docs/skills
# https://geminicli.com/docs/cli/skills/
# https://antigravity.google/docs/skills
LOADED_SKILL_FOLDERS = (
    LoadedSkillFolders(
        tool="cursor",
        effect="Cursor shows them twice",
        parents=(".claude", ".cursor", ".agents", ".codex"),
    ),
    LoadedSkillFolders(
        tool="gemini",
        effect="Gemini CLI uses one by folder precedence",
        parents=(".agents", ".gemini"),
    ),
    LoadedSkillFolders(
        tool="gemini",
        effect="the Antigravity CLI uses one by folder precedence",
        parents=(".agents", ".gemini", ".gemini/config", ".gemini/antigravity-cli"),
    ),
    LoadedSkillFolders(
        tool="gemini",
        effect="Antigravity uses one by folder precedence",
        parents=(".agents", ".gemini/config", ".gemini/antigravity"),
    ),
)


def duplicate_results(context: Context) -> list[Result]:
    results = []
    reported: set[frozenset[Path]] = set()
    for loaded in LOADED_SKILL_FOLDERS:
        if loaded.tool not in selected_tools(context.tool):
            continue
        folders = {
            folder: {path.parent.name for path in folder.glob("*/SKILL.md")}
            for folder in (
                context.home / parent / "skills" for parent in loaded.parents
            )
        }
        for first, second in combinations(folders, 2):
            pair = frozenset((first, second))
            duplicates = folders[first] & folders[second]
            if not duplicates or pair in reported:
                continue
            reported.add(pair)
            results.append(
                Result(
                    group="skills",
                    check="duplicates",
                    status="warn",
                    detail=(
                        f"in both {first} and {second} ({loaded.effect}): "
                        + ", ".join(sorted(duplicates))
                    ),
                    fix="review the copies and back up redundant ones before removing them",
                )
            )
    return results


def check_skills_installed(context: Context) -> list[Result]:
    results = []
    for folder in skill_folders(context.tool, context.home):
        results += missing_results(context, folder) + validation_results(folder)
    return results + discovery_results(context) + duplicate_results(context)
