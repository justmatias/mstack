from pathlib import Path

from mstack.platform import codex_folder

TOOLS = ("claude", "cursor", "codex", "gemini")
FOLDER_README = "README.md"
# Names that a copy may carry and that never make it differ from the checkout.
IGNORED_NAMES = frozenset({".DS_Store", "__pycache__", ".mstack-backups"})


def selected_tools(tool: str) -> set[str]:
    return {"claude", "cursor"} if tool == "both" else set(tool.split(","))


def uses_claude(tool: str) -> bool:
    return "claude" in selected_tools(tool)


def uses_cursor(tool: str) -> bool:
    return "cursor" in selected_tools(tool)


def uses_codex(tool: str) -> bool:
    return "codex" in selected_tools(tool)


def uses_gemini(tool: str) -> bool:
    """Gemini CLI and Antigravity, which share the ~/.gemini folder."""
    return "gemini" in selected_tools(tool)


def copied_folders(*, tool: str, home: Path, folder: str) -> list[Path]:
    """Return install folders for copied skills or agents.

    Cursor also loads Claude's folders, so it needs its own copy only without Claude.
    """
    if uses_claude(tool):
        return [home / ".claude" / folder]
    return [home / ".cursor" / folder] if uses_cursor(tool) else []


def agent_folders(tool: str, home: Path) -> list[Path]:
    folders = copied_folders(tool=tool, home=home, folder="agents")
    if uses_gemini(tool):
        # https://antigravity.google/docs/subagents
        folders.append(home / ".gemini" / "config" / "agents")
    return folders


def skill_folders(tool: str, home: Path) -> list[Path]:
    if not (uses_codex(tool) or uses_gemini(tool)):
        return copied_folders(tool=tool, home=home, folder="skills")
    # Cursor, Gemini CLI and Antigravity also load the folder Codex reads.
    # https://developers.openai.com/codex/skills
    # https://cursor.com/docs/skills
    # https://geminicli.com/docs/cli/skills/
    # https://antigravity.google/docs/skills
    claude = [home / ".claude" / "skills"] if uses_claude(tool) else []
    return [*claude, home / ".agents" / "skills"]


def managed_instructions(tool: str, home: Path) -> dict[str, Path]:
    """Each selected tool's global instructions file that holds the rules block."""
    files = {}
    if uses_codex(tool):
        files["codex"] = codex_instructions(codex_folder(home))
    if uses_gemini(tool):
        # Gemini CLI and Antigravity both read it.
        # https://geminicli.com/docs/cli/gemini-md/
        # https://antigravity.google/docs/rules-workflows
        files["gemini"] = home / ".gemini" / "GEMINI.md"
    return files


def codex_instructions(folder: Path) -> Path:
    override = folder / "AGENTS.override.md"
    if override.is_file() and override.read_bytes().strip():
        return override
    return folder / "AGENTS.md"


def skill_sources(checkout: Path) -> dict[str, Path]:
    """Each skill's folder in the checkout, by name.

    The checkout groups skills by topic (`skills/<group>/<name>`), but they are
    installed flat, so the name is the key and the group is not part of it.
    """
    skills_folder = checkout / "skills"
    folders = [*skills_folder.glob("*/SKILL.md"), *skills_folder.glob("*/*/SKILL.md")]
    return {path.parent.name: path.parent for path in sorted(folders)}


def skill_names(checkout: Path) -> list[str]:
    return list(skill_sources(checkout))


def rule_names(checkout: Path) -> list[str]:
    return [mdc.stem for mdc in sorted((checkout / "rules").glob("*.mdc"))]


def agent_names(checkout: Path) -> list[str]:
    return [
        path.stem
        for path in sorted((checkout / "agents").glob("*.md"))
        if path.name != FOLDER_README
    ]


def file_content(path: Path) -> bytes:
    """A file's bytes with CRLF read as LF: a copy written on Windows is the same."""
    return path.read_bytes().replace(b"\r\n", b"\n")


def tree_files(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): file_content(path)
        for path in root.rglob("*")
        if path.is_file()
        and not any(part in IGNORED_NAMES for part in path.relative_to(root).parts)
    }


def same_tree(source: Path, installed: Path) -> bool:
    return tree_files(source) == tree_files(installed)
