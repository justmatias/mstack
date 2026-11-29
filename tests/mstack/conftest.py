import sys
from pathlib import Path

import pytest
import yaml

from mstack import platform
from tests.conftest import REPOSITORY_ROOT
from tests.helpers import run_command

RULE_FILES = sorted((REPOSITORY_ROOT / "rules").glob("*.mdc"))


@pytest.fixture
def run_mstack():
    def run(command: str, *arguments: str, working_directory: Path = REPOSITORY_ROOT):
        return run_command(
            [sys.executable, "-m", "mstack", command, *arguments], working_directory
        )

    return run


@pytest.fixture
def expected_rendering():
    """The conversion setup-mstack step 3 describes, written independently."""

    def credit(frontmatter: str) -> str:
        metadata = (yaml.safe_load(frontmatter) or {}).get("metadata") or {}
        if "adapted-from" not in metadata:
            return ""
        return (
            f"\n\nAdapted from {metadata['adapted-from']} "
            f"License: {metadata['upstream-license']}."
        )

    def expected(mdc_text: str) -> str:
        _, frontmatter, body = mdc_text.split("---\n", 2)
        globs_line = next(
            (line for line in frontmatter.splitlines() if line.startswith("globs:")),
            None,
        )
        body = body.split("## Checks")[0].strip() + credit(frontmatter)
        if globs_line is None:
            return f"{body}\n"
        globs = globs_line.removeprefix("globs:").strip().strip('"')
        return f"Applies to files matching `{globs}`.\n\n{body}\n"

    return expected


@pytest.fixture(params=RULE_FILES, ids=lambda path: path.stem)
def rule_file(request):
    return request.param


@pytest.fixture
def proc_version(tmp_path: Path):
    def write(text: str) -> Path:
        path = tmp_path / "version"
        path.write_text(text, encoding="utf-8")
        return path

    return write


@pytest.fixture
def windows_commands(monkeypatch: pytest.MonkeyPatch):
    """Fake cmd.exe and wslpath: map each command name to its output (None fails)."""

    def install(outputs: dict[str, str | None]) -> None:
        platform.windows_profile_from_cmd.cache_clear()
        monkeypatch.setattr(
            platform, "run_quiet", lambda command: outputs.get(command[0])
        )

    yield install
    platform.windows_profile_from_cmd.cache_clear()


@pytest.fixture(params=[("win32", "windows"), ("darwin", "macos")])
def platform_case(request):
    return request.param


@pytest.fixture(
    params=[
        {"cmd.exe": None, "wslpath": "/mnt/c/Users/me"},
        {"cmd.exe": "%USERPROFILE%", "wslpath": "/mnt/c/Users/me"},
        {"cmd.exe": "C:\\Users\\me", "wslpath": None},
    ],
    ids=["no-cmd", "unexpanded", "no-wslpath"],
)
def unavailable_windows_commands(request):
    return request.param


@pytest.fixture(params=["linux", "macos", "windows"])
def native_platform(request):
    return request.param
