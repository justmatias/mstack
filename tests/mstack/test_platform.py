import logging
from pathlib import Path

from mstack.platform import detect, tool_homes, wsl_windows_home

NO_OVERRIDE: dict[str, str] = {}


def test_detect_returns_native_platform_when_system_is_windows_or_macos(
    platform_case, proc_version
):
    system, expected = platform_case

    assert detect(system, proc_version("Linux microsoft"), NO_OVERRIDE) == expected


def test_detect_returns_wsl_when_proc_version_mentions_microsoft(proc_version):
    version = proc_version("Linux version 5.15.167.4-microsoft-standard-WSL2")

    assert detect("linux", version, NO_OVERRIDE) == "wsl"


def test_detect_returns_linux_when_proc_version_is_generic(proc_version):
    assert (
        detect("linux", proc_version("Linux version 6.8.0-generic"), NO_OVERRIDE)
        == "linux"
    )


def test_detect_returns_linux_when_proc_version_is_missing(tmp_path: Path):
    assert detect("linux", tmp_path / "missing", NO_OVERRIDE) == "linux"


def test_detect_uses_override_when_platform_is_set(proc_version):
    environ = {"MSTACK_PLATFORM": "wsl"}

    assert detect("linux", proc_version("Linux"), environ) == "wsl"


def test_windows_home_uses_override_when_path_is_set(windows_commands):
    windows_commands({"cmd.exe": "C:\\Users\\other", "wslpath": "/mnt/c/Users/other"})

    assert wsl_windows_home({"MSTACK_WINDOWS_HOME": "/mnt/d/me"}) == Path("/mnt/d/me")


def test_windows_home_uses_translated_profile_when_commands_succeed(windows_commands):
    windows_commands({"cmd.exe": "C:\\Users\\me", "wslpath": "/mnt/c/Users/me"})

    assert wsl_windows_home(NO_OVERRIDE) == Path("/mnt/c/Users/me")


def test_windows_home_is_none_when_windows_does_not_answer(
    windows_commands, unavailable_windows_commands
):
    windows_commands(unavailable_windows_commands)

    assert wsl_windows_home(NO_OVERRIDE) is None


def test_tool_homes_use_user_home_when_platform_is_native(native_platform):
    homes = tool_homes(native_platform, NO_OVERRIDE)

    assert homes == {"claude": Path.home(), "cursor": Path.home()}


def test_cursor_uses_windows_profile_when_platform_is_wsl():
    homes = tool_homes("wsl", {"MSTACK_WINDOWS_HOME": "/mnt/c/Users/me"})

    assert homes == {"claude": Path.home(), "cursor": Path("/mnt/c/Users/me")}


def test_wsl_falls_back_with_warning_when_windows_profile_is_missing(
    windows_commands, caplog
):
    windows_commands({})

    with caplog.at_level(logging.WARNING):
        homes = tool_homes("wsl", NO_OVERRIDE)

    assert homes["cursor"] == Path.home()
    assert "MSTACK_WINDOWS_HOME" in caplog.text
