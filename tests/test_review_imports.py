import sys
from pathlib import Path

from .conftest import REPOSITORY_ROOT
from .helpers import run_command


def test_warns_without_failing_when_package_imports_need_review(
    tmp_path: Path,
) -> None:
    source = tmp_path / "sample.py"
    source.write_text(
        "from app.feature.implementation import Action\n"
        "from helpers . feature . detail . implementation import Action\n"
        "from .feature.implementation import Action\n"
        "from . import feature\n"
        "from app.feature import Action\n"
        "from ..feature.implementation import Action\n"
        "from vendor.sdk.v2.models import Item\n",
        encoding="utf-8",
    )

    completed = run_command(
        [
            sys.executable,
            str(REPOSITORY_ROOT / "lint" / "advisory" / "review_imports.py"),
            "--package",
            "app",
            "--package",
            "helpers",
            source.name,
        ],
        tmp_path,
    )

    assert completed.returncode == 0, completed.stderr
    assert [
        line.split(":", 3)[1:3]
        for line in completed.stdout.splitlines()
        if "warning[review-package-import]" in line
    ] == [["1", "1"], ["2", "1"], ["3", "1"], ["4", "1"]]
