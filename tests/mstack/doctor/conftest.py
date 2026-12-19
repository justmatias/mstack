import shutil
import subprocess
from pathlib import Path

import pytest

from mstack.doctor.model import Context
from mstack.doctor.targets import skill_sources
from mstack.render import main as render_main
from mstack.render import render_rule
from tests.conftest import REPOSITORY_ROOT
from tests.mstack.helpers import git, init_git_repository


@pytest.fixture
def home(tmp_path: Path) -> Path:
    home = tmp_path / "home"
    home.mkdir()
    return home


@pytest.fixture
def _patch_home(
    *, home: Path, monkeypatch: pytest.MonkeyPatch, _unset_codex_home: None
) -> None:
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))


@pytest.fixture
def checkout(tmp_path: Path) -> Path:
    """A committed copy of the skills and rules, so tests can change upstream."""
    checkout = tmp_path / "checkout"
    ignore = shutil.ignore_patterns("__pycache__")
    for folder in ("skills", "rules", "agents"):
        source = REPOSITORY_ROOT / folder
        destination = checkout / folder
        if source.is_dir():
            shutil.copytree(source, destination, ignore=ignore)
        else:
            destination.mkdir(parents=True)
    (checkout / "rules" / "error-handling.mdc").write_text(
        "# Error handling\n\n- Explain recovery decisions.\n",
        encoding="utf-8",
    )
    return init_git_repository(checkout)


@pytest.fixture
def _install_for_claude(
    *,
    home: Path,
    checkout: Path,
    _patch_home: None,  # pylint: disable=unused-argument  # home is patched first
) -> None:
    """Writes what setup leaves for Claude Code: every skill and rendered rule."""
    for name, skill in skill_sources(checkout).items():
        shutil.copytree(skill, home / ".claude" / "skills" / name)
    rules = home / ".claude" / "rules"
    rules.mkdir(parents=True)
    for mdc in (checkout / "rules").glob("*.mdc"):
        (rules / f"{mdc.stem}.md").write_text(
            render_rule(mdc.read_text(encoding="utf-8")), encoding="utf-8"
        )


@pytest.fixture
def context(
    *,
    home: Path,
    checkout: Path,
    _patch_home: None,  # pylint: disable=unused-argument  # home is patched first
):
    def build(**overrides) -> Context:
        values = {"home": home, "tool": "claude", "checkout": checkout} | overrides
        return Context(**values)

    return build


@pytest.fixture
def codex_folder(home: Path) -> Path:
    return home / "codex-profile"


@pytest.fixture
def _install_for_codex(
    *,
    capsys,
    home,
    codex_folder,
    checkout,
    monkeypatch,
    _patch_home: None,  # pylint: disable=unused-argument  # home is patched first
) -> None:
    codex_folder.mkdir()
    monkeypatch.setenv("CODEX_HOME", str(codex_folder))
    for name, source in skill_sources(checkout).items():
        shutil.copytree(source, home / ".agents" / "skills" / name)
    assert render_main(["--combined", str(checkout)]) == 0
    block = capsys.readouterr().out
    (codex_folder / "AGENTS.md").write_text(
        f"Personal guidance.\n\n{block}", encoding="utf-8"
    )


@pytest.fixture
def gemini_folder(home: Path) -> Path:
    return home / ".gemini"


@pytest.fixture
def _install_for_gemini(
    *,
    capsys,
    home,
    gemini_folder,
    checkout,
    _patch_home: None,  # pylint: disable=unused-argument  # home is patched first
) -> None:
    """Writes what setup leaves for Gemini CLI and Antigravity, which share ~/.gemini."""
    for name, source in skill_sources(checkout).items():
        shutil.copytree(source, home / ".agents" / "skills" / name)
    shutil.copytree(checkout / "agents", gemini_folder / "config" / "agents")
    manifest = gemini_folder / "config" / "skills.json"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(
        '{"entries": [{"path": "~/.agents/skills"}]}\n', encoding="utf-8"
    )
    assert render_main(["--combined", str(checkout)]) == 0
    block = capsys.readouterr().out
    (gemini_folder / "GEMINI.md").write_text(
        f"Personal guidance.\n\n{block}", encoding="utf-8"
    )


@pytest.fixture(params=["codex,gemini", "cursor,gemini"])
def tools_sharing_agents_skills(request) -> str:
    return request.param


@pytest.fixture
def origin_with_tag(checkout: Path, tmp_path: Path):
    def tag(version: str) -> None:
        origin = tmp_path / "origin.git"
        subprocess.run(["git", "init", "--quiet", "--bare", str(origin)], check=True)
        git(checkout, "remote", "add", "origin", str(origin))
        git(checkout, "tag", version)
        git(checkout, "push", "--quiet", "origin", "--tags")

    return tag
