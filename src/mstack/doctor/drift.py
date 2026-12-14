import re
from pathlib import Path

from mstack.doctor.model import REPAIR_FIX, Context, Result
from mstack.doctor.rules import managed_block
from mstack.doctor.targets import (
    agent_folders,
    agent_names,
    file_content,
    managed_instructions,
    rule_names,
    same_tree,
    skill_folders,
    skill_sources,
    uses_claude,
    uses_codex,
    uses_cursor,
    uses_gemini,
)
from mstack.render import FrontmatterError, render_combined_rules, render_rule

# mstack v6 settings ran the agent hooks as `mstack hook`, which moved to rulepack.
LEGACY_HOOK = re.compile(r"\bmstack hook (post-edit|stop)\b")
BACKUPS = ".mstack-backups"


def drifted(*, kind: str, name: str, installed: Path) -> Result:
    return Result(
        group="drift",
        check=f"{kind} {name}",
        status="warn",
        detail=f"{installed} differs from the checkout",
        fix=REPAIR_FIX,
    )


def find_skill_drift(context: Context, checkout: Path) -> list[Result]:
    results = []
    for folder in skill_folders(context.tool, context.home):
        for name, source in skill_sources(checkout).items():
            installed = folder / name
            if (installed / "SKILL.md").is_file() and not same_tree(source, installed):
                results.append(drifted(kind="skill", name=name, installed=installed))
    return results


def find_agent_drift(context: Context, checkout: Path) -> list[Result]:
    results = []
    for folder in agent_folders(context.tool, context.home):
        for name in agent_names(checkout):
            installed = folder / f"{name}.md"
            source = checkout / "agents" / f"{name}.md"
            if installed.is_file() and file_content(installed) != file_content(source):
                results.append(drifted(kind="agent", name=name, installed=installed))
    return results


def find_rule_drift(context: Context, checkout: Path) -> list[Result]:
    if not uses_claude(context.tool):
        return []
    results = []
    folder = context.home / ".claude" / "rules"
    for name in rule_names(checkout):
        installed = folder / f"{name}.md"
        if not installed.is_file():
            continue
        try:
            expected = render_rule(
                (checkout / "rules" / f"{name}.mdc").read_text(encoding="utf-8")
            )
        except FrontmatterError as error:
            results.append(
                Result(
                    group="drift",
                    check=f"rule {name}",
                    status="error",
                    detail=f"the checkout's rule cannot be rendered: {error}",
                )
            )
            continue
        if file_content(installed).decode("utf-8") != expected:
            results.append(drifted(kind="rule", name=name, installed=installed))
    return results


def find_managed_rule_drift(context: Context, checkout: Path) -> list[Result]:
    installed = {
        tool: (path, block)
        for tool, path in managed_instructions(context.tool, context.home).items()
        if (block := managed_block(path)) is not None
    }
    if not installed:
        return []
    try:
        expected = render_combined_rules(checkout)
    except FrontmatterError as error:
        return [
            Result(
                group="drift",
                check=f"rule {tool}",
                status="error",
                detail=f"the checkout's rules cannot be rendered: {error}",
            )
            for tool in installed
        ]
    return [
        drifted(kind="rule", name=tool, installed=path)
        for tool, (path, block) in installed.items()
        if block != expected
    ]


def list_settings_files(context: Context) -> list[Path]:
    files = []
    if uses_claude(context.tool):
        files.append(context.home / ".claude" / "settings.json")
    if uses_cursor(context.tool):
        files.append(context.home / ".cursor" / "hooks.json")
    if uses_codex(context.tool):
        # Setup merges Codex hooks into an inline [hooks] table when one exists.
        files += [context.codex / "hooks.json", context.codex / "config.toml"]
    if uses_gemini(context.tool):
        files.append(context.home / ".gemini" / "settings.json")
    return files


def find_legacy_hook_settings(context: Context) -> list[Result]:
    return [
        Result(
            group="drift",
            check=f"settings {path.name}",
            status="error",
            detail=f"{path} runs `mstack hook`, which is now `rulepack hook`",
            fix=REPAIR_FIX,
        )
        for path in list_settings_files(context)
        if path.is_file() and LEGACY_HOOK.search(path.read_text(encoding="utf-8"))
    ]


def find_nested_backups(context: Context) -> list[Result]:
    """Backups inside a folder the tools load, however deep, which load as duplicates."""
    folders = agent_folders(context.tool, context.home)
    if uses_claude(context.tool):
        folders.append(context.home / ".claude" / "rules")
    if uses_codex(context.tool):
        folders.append(context.codex / "agents")
    return [
        Result(
            group="drift",
            check=f"backups {folder.name}",
            status="error",
            detail=f"{folder / BACKUPS} loads its old copies as duplicates",
            fix=f"move each batch to {folder.parent / BACKUPS}/<batch>/{folder.name}/ "
            f"and delete the empty {folder / BACKUPS}",
        )
        for folder in folders
        if (folder / BACKUPS).is_dir()
    ]


def check_drift(context: Context) -> list[Result]:
    """Installed files that setup or /repair must rewrite.

    Settings that still run the v6 hook command fail on every agent edit, and
    backups inside a loaded folder load as duplicates, so both are reported even
    without a checkout. Other copies are compared with the
    checkout. Doctor does not know why a copy differs: the user may have edited
    it, or the checkout may have moved on. The repair skill reads the diff and the
    checkout's history to tell which, and asks before touching the user's edits.
    """
    always_checked = find_legacy_hook_settings(context) + find_nested_backups(context)
    checkout = context.checkout
    if checkout is None or not checkout.is_dir():
        return always_checked
    results = (
        always_checked
        + find_skill_drift(context, checkout)
        + find_rule_drift(context, checkout)
        + find_managed_rule_drift(context, checkout)
        + find_agent_drift(context, checkout)
    )
    if results:
        return results
    return [
        Result(
            group="drift",
            check="checkout",
            status="ok",
            detail="every installed skill, rule and agent matches the checkout",
        )
    ]
