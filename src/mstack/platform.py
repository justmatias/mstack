import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Literal

Platform = Literal["linux", "macos", "windows"]


def codex_folder(home: Path) -> Path:
    # https://developers.openai.com/codex/guides/agents-md
    override = os.environ.get("CODEX_HOME")
    return Path(override).expanduser() if override else home / ".codex"


def detect(system: str | None = None) -> Platform:
    system = system or sys.platform
    if system == "win32":
        return "windows"
    if system == "darwin":
        return "macos"
    return "linux"


def run_quiet(command: list[str]) -> str | None:
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, check=False, timeout=30
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    output = completed.stdout.strip()
    return output if completed.returncode == 0 and output else None


def tool_folders(home: Path) -> dict[str, Path]:
    return {
        "claude": home / ".claude",
        "cursor": home / ".cursor",
        "codex": codex_folder(home),
        "gemini": home / ".gemini",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="mstack platform",
        description="Print the detected platform and each tool's user folder.",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON.")
    arguments = parser.parse_args(argv)
    platform = detect()
    folders = tool_folders(Path.home())
    if arguments.json:
        payload = {
            "platform": platform,
            "home": str(Path.home()),
            "folders": {tool: str(folder) for tool, folder in folders.items()},
        }
        sys.stdout.write(json.dumps(payload, indent=2) + "\n")
        return 0
    lines = [f"platform: {platform}"]
    lines.extend(f"{tool}: {folder}" for tool, folder in folders.items())
    sys.stdout.write("\n".join(lines) + "\n")
    return 0
