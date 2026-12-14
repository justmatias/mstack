import importlib.metadata
import shutil
import subprocess

from mstack.doctor.model import Context, Result, install_fix


def run_version(executable: str) -> str | None:
    try:
        completed = subprocess.run(
            [executable, "--version"],
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if completed.returncode != 0:
        return None
    return (completed.stdout or completed.stderr).strip()


def check_cli(context: Context) -> list[Result]:
    running = importlib.metadata.version("mstack")
    found = shutil.which("mstack")
    if found:
        reported = run_version(found)
        if reported == f"mstack {running}":
            return [
                Result(
                    group="cli",
                    check="mstack",
                    status="ok",
                    detail=f"{found} ({running})",
                )
            ]
        detail = (
            f"{found} reports {reported or 'no version'}, but this is mstack {running}"
        )
    else:
        detail = "'mstack' is not on PATH; the skills run it as 'mstack <command>'"
    return [
        Result(
            group="cli",
            check="mstack",
            status="error",
            detail=detail,
            fix=install_fix(context),
        )
    ]
