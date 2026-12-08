import argparse
import re
import subprocess
from pathlib import Path

import yaml


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Review relative imports and deep imports from named first-party packages."
    )
    parser.add_argument("--package", action="append", required=True)
    parser.add_argument("paths", nargs="*", default=["."])
    arguments = parser.parse_args()
    if not all(package.isidentifier() for package in arguments.package):
        parser.error("--package must be a top-level Python package name")

    rule_path = Path(__file__).parents[1] / "rules" / "review-package-import.yml"
    rule = yaml.safe_load(rule_path.read_text(encoding="utf-8"))
    packages = "|".join(re.escape(package) for package in arguments.package)
    rule["utils"]["first-party-root"]["regex"] = f"^(?:{packages})$"
    command = [
        "ast-grep",
        "scan",
        "--inline-rules",
        yaml.safe_dump(rule),
        "--report-style",
        "short",
        "--",
        *arguments.paths,
    ]
    return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
