from pathlib import Path

import pytest

from mstack.platform import detect, tool_folders


def test_detect_returns_platform_name_when_system_is_known(platform_case):
    system, expected = platform_case

    assert detect(system) == expected


@pytest.mark.usefixtures("_unset_codex_home")
def test_tool_folders_are_in_the_user_home_when_codex_home_is_unset(
    tmp_path: Path,
) -> None:
    assert tool_folders(tmp_path) == {
        "claude": tmp_path / ".claude",
        "cursor": tmp_path / ".cursor",
        "codex": tmp_path / ".codex",
        "gemini": tmp_path / ".gemini",
    }
