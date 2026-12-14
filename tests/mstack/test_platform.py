from pathlib import Path

from mstack.platform import detect, tool_folders


def test_detect_returns_platform_name_when_system_is_known(platform_case):
    system, expected = platform_case

    assert detect(system) == expected


def test_tool_folders_are_in_the_user_home_when_codex_home_is_unset(
    monkeypatch, tmp_path: Path
):
    monkeypatch.delenv("CODEX_HOME", raising=False)

    assert tool_folders(tmp_path) == {
        "claude": tmp_path / ".claude",
        "cursor": tmp_path / ".cursor",
        "codex": tmp_path / ".codex",
        "gemini": tmp_path / ".gemini",
    }
