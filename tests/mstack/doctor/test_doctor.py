import shutil
import sys
from pathlib import Path

import pytest

import mstack.doctor
from mstack.doctor.cli import check_cli
from mstack.doctor.drift import check_drift
from mstack.doctor.rules import check_rules
from mstack.doctor.skills import check_skills_installed
from mstack.doctor.targets import skill_sources
from mstack.doctor.tools import check_tools
from mstack.doctor.version import check_version
from tests.mstack.doctor.helpers import (
    append_line,
    collect_drift_rows,
    collect_statuses,
    run_doctor,
)


def test_doctor_reports_missing_skills_and_rules_when_nothing_is_installed(context):
    results = check_skills_installed(context()) + check_rules(context())

    assert collect_statuses(results) == {
        ("skills", "installed"): "error",
        ("rules", "installed"): "error",
    }
    assert all(result.fix for result in results)


@pytest.mark.usefixtures("_install_for_claude")
def test_doctor_passes_when_skills_and_rules_are_installed(context):
    results = check_skills_installed(context()) + check_rules(context())

    assert set(collect_statuses(results).values()) == {"ok"}


@pytest.mark.usefixtures("_install_for_claude")
def test_doctor_warns_when_both_tools_have_the_same_skill(context, home: Path):
    shutil.copytree(
        home / ".claude" / "skills" / "sync",
        home / ".cursor" / "skills" / "sync",
    )

    results = check_skills_installed(context(tool="both"))

    assert collect_statuses(results)[("skills", "duplicates")] == "warn"


@pytest.mark.usefixtures("_install_for_claude")
def test_doctor_reports_an_error_when_a_skill_is_broken(context, home: Path):
    skill = home / ".claude" / "skills" / "sync" / "SKILL.md"
    text = skill.read_text(encoding="utf-8")
    skill.write_text(text.replace("name: sync", "name: other"), encoding="utf-8")

    results = check_skills_installed(context())

    assert collect_statuses(results)[("skills", "valid")] == "error"


@pytest.mark.usefixtures("_install_for_claude")
def test_doctor_reports_an_error_when_a_rule_keeps_its_frontmatter(context, home: Path):
    rule = home / ".claude" / "rules" / "error-handling.md"
    text = rule.read_text(encoding="utf-8")
    rule.write_text("---\nalwaysApply: true\n---\n" + text, encoding="utf-8")

    results = check_rules(context())

    assert collect_statuses(results) == {("rules", "frontmatter"): "error"}


def test_doctor_skips_claude_rules_when_only_cursor_is_used(context):
    assert not check_rules(context(tool="cursor"))
    detail = check_skills_installed(context(tool="cursor"))[0].detail
    assert str(Path(".cursor") / "skills") in detail


@pytest.mark.usefixtures("_install_for_claude")
def test_drift_passes_when_every_copy_matches_the_checkout(context):
    assert collect_drift_rows(check_drift(context())) == [("checkout", "ok")]


@pytest.mark.usefixtures("_install_for_claude")
def test_drift_warns_when_the_installed_skill_was_edited(context, home: Path):
    append_line(home / ".claude" / "skills" / "sync" / "SKILL.md")

    results = check_drift(context())

    assert collect_drift_rows(results) == [("skill sync", "warn")]
    assert results[0].fix


@pytest.mark.usefixtures("_install_for_claude")
def test_drift_warns_when_the_checkout_skill_changed(context, checkout: Path):
    (skill_sources(checkout)["sync"] / "references" / "new.md").write_text(
        "New.\n", encoding="utf-8"
    )

    assert collect_drift_rows(check_drift(context())) == [("skill sync", "warn")]


@pytest.mark.usefixtures("_install_for_claude")
def test_drift_warns_when_the_installed_rule_differs_from_the_rendered_one(
    context, home: Path
):
    append_line(home / ".claude" / "rules" / "naming.md")

    assert collect_drift_rows(check_drift(context())) == [("rule naming", "warn")]


@pytest.mark.usefixtures("_install_for_claude")
def test_drift_ignores_files_when_they_are_backups_or_caches(context, home: Path):
    skill = home / ".claude" / "skills" / "sync"
    (skill / "__pycache__").mkdir()
    (skill / "__pycache__" / "module.pyc").write_bytes(b"cache")
    (skill / ".DS_Store").write_bytes(b"finder")

    assert collect_drift_rows(check_drift(context())) == [("checkout", "ok")]


@pytest.mark.usefixtures("_install_for_claude")
def test_drift_reports_an_error_when_a_backup_sits_inside_the_agents_folder(
    context, home: Path
):
    batch = home / ".claude" / "agents" / ".mstack-backups" / "20261204-165539"
    batch.mkdir(parents=True)
    (batch / "helper.md").write_text("Old.\n", encoding="utf-8")

    assert collect_drift_rows(check_drift(context())) == [("backups agents", "error")]


@pytest.mark.usefixtures("_install_for_claude")
def test_drift_warns_when_the_installed_agent_differs(
    *, context, checkout: Path, home: Path
):
    agent = "---\nname: helper\ndescription: Helps.\n---\n\nHelp.\n"
    (checkout / "agents" / "helper.md").write_text(agent, encoding="utf-8")
    installed = home / ".claude" / "agents" / "helper.md"
    installed.parent.mkdir(parents=True)
    installed.write_text(agent + "Edited.\n", encoding="utf-8")

    assert collect_drift_rows(check_drift(context())) == [("agent helper", "warn")]


def test_drift_skips_items_when_they_are_not_installed(context):
    assert collect_drift_rows(check_drift(context())) == [("checkout", "ok")]


def test_tools_check_reports_each_tool_when_it_is_missing(
    context, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setattr("mstack.doctor.tools.shutil.which", lambda name: None)

    results = check_tools(context())

    assert collect_statuses(results) == {
        ("tools", "uv"): "error",
        ("tools", "git"): "error",
        ("tools", "gh"): "warn",
    }


def test_cli_check_fails_when_mstack_is_missing_from_path(
    context, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setattr("mstack.doctor.cli.shutil.which", lambda name: None)

    results = check_cli(context())

    assert collect_statuses(results) == {("cli", "mstack"): "error"}
    assert (results[0].fix or "").startswith("uv tool install --editable")


@pytest.mark.skipif(sys.platform == "win32", reason="runs a POSIX shell script")
def test_cli_check_fails_when_mstack_on_path_has_another_version(
    *, context, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    other = tmp_path / "bin" / "mstack"
    other.parent.mkdir()
    other.write_text("#!/bin/sh\necho 'mstack 0.0.1'\n")
    other.chmod(0o755)
    monkeypatch.setattr("mstack.doctor.cli.shutil.which", lambda name: str(other))

    results = check_cli(context())

    assert collect_statuses(results) == {
        ("cli", "mstack"): "error",
    }
    assert "0.0.1" in results[0].detail


@pytest.mark.usefixtures("_install_for_codex")
def test_codex_doctor_passes_when_the_shared_skills_and_block_match(
    *, codex_folder, capsys, checkout, monkeypatch
):
    monkeypatch.setattr(
        mstack.doctor, "CHECKS", [check_skills_installed, check_rules, check_drift]
    )

    exit_code, report = run_doctor(capsys, "--checkout", str(checkout))

    assert exit_code == 0, report
    assert report["tool"] == "codex"
    assert all(result["status"] == "ok" for result in report["results"])
    text = (codex_folder / "AGENTS.md").read_text(encoding="utf-8")
    assert "Explain recovery decisions." in text
    assert "Applies to files matching" in text
    assert "## Checks" not in text


@pytest.mark.usefixtures("_install_for_codex")
def test_codex_rules_reports_a_missing_block_when_an_override_takes_precedence(
    codex_folder, context
):
    override = codex_folder / "AGENTS.override.md"
    override.write_text("Temporary guidance.\n", encoding="utf-8")

    results = check_rules(context(tool="codex"))

    assert collect_statuses(results) == {("rules", "codex"): "error"}
    assert str(override) in results[0].detail


@pytest.mark.usefixtures("_install_for_codex")
def test_codex_rule_drift_warns_when_the_managed_block_differs(codex_folder, context):
    path = codex_folder / "AGENTS.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(
        text.replace("Explain recovery decisions.", "Edited guidance."),
        encoding="utf-8",
    )

    assert collect_drift_rows(check_drift(context(tool="codex"))) == [
        ("rule codex", "warn")
    ]


@pytest.mark.usefixtures("_install_for_codex")
def test_cursor_shares_the_codex_skills_when_home_matches(context):
    results = check_skills_installed(context(tool="cursor,codex"))

    assert [result.status for result in results if result.check == "installed"] == [
        "ok"
    ]


@pytest.mark.usefixtures("_install_for_codex", "_install_for_claude")
def test_cursor_warns_when_required_claude_and_codex_copies_overlap(context):
    results = check_skills_installed(context(tool="claude,cursor,codex"))

    assert collect_statuses(results)[("skills", "duplicates")] == "warn"


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_doctor_passes_when_the_shared_skills_block_and_agents_match(
    *, gemini_folder, capsys, checkout, monkeypatch
):
    monkeypatch.setattr(
        mstack.doctor, "CHECKS", [check_skills_installed, check_rules, check_drift]
    )

    exit_code, report = run_doctor(capsys, "--checkout", str(checkout))

    assert exit_code == 0, report
    assert report["tool"] == "gemini"
    assert all(result["status"] == "ok" for result in report["results"])
    details = [result["detail"] for result in report["results"]]
    assert f"mstack rules in {gemini_folder / 'GEMINI.md'}" in details


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_rules_reports_an_error_when_the_managed_block_is_missing(
    gemini_folder, context
):
    (gemini_folder / "GEMINI.md").write_text("Personal guidance.\n", encoding="utf-8")

    results = check_rules(context(tool="gemini"))

    assert collect_statuses(results) == {("rules", "gemini"): "error"}
    assert str(gemini_folder / "GEMINI.md") in results[0].detail


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_drift_warns_when_the_managed_block_differs(gemini_folder, context):
    path = gemini_folder / "GEMINI.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(
        text.replace("Explain recovery decisions.", "Edited guidance."),
        encoding="utf-8",
    )

    assert collect_drift_rows(check_drift(context(tool="gemini"))) == [
        ("rule gemini", "warn")
    ]


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_drift_warns_when_the_antigravity_agent_differs(gemini_folder, context):
    append_line(gemini_folder / "config" / "agents" / "comment-sicko.md")

    assert collect_drift_rows(check_drift(context(tool="gemini"))) == [
        ("agent comment-sicko", "warn")
    ]


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_uses_one_skills_copy_when_another_shared_tool_is_selected(
    *, context, home: Path, tools_sharing_agents_skills: str
):
    results = check_skills_installed(context(tool=tools_sharing_agents_skills))

    statuses = collect_statuses(results)
    assert statuses[("skills", "installed")] == "ok"
    assert ("skills", "duplicates") not in statuses
    installed = next(result for result in results if result.check == "installed")
    assert str(home / ".agents" / "skills") in installed.detail


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_warns_when_antigravity_loads_a_second_copy(gemini_folder, context):
    shutil.copytree(
        gemini_folder.parent / ".agents" / "skills" / "sync",
        gemini_folder / "config" / "skills" / "sync",
    )

    results = check_skills_installed(context(tool="gemini"))

    duplicates = [result for result in results if result.check == "duplicates"]
    assert [result.status for result in duplicates] == ["warn"]
    assert "Antigravity" in duplicates[0].detail


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_errors_when_shared_skills_are_not_registered(gemini_folder, context):
    manifest = gemini_folder / "config" / "skills.json"
    assert manifest.is_file()
    manifest.unlink()
    assert not manifest.exists()

    results = check_skills_installed(context(tool="gemini"))

    discovery = [result for result in results if result.check == "discovery"]
    assert [result.status for result in discovery] == ["error"]
    assert str(manifest) in discovery[0].detail


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_discovery_passes_when_manifest_uses_home_relative_path(
    gemini_folder, context
):
    manifest = gemini_folder / "config" / "skills.json"
    manifest.write_text(
        '{"entries": [{"path": "~/other"}, {"path": "~/.agents/skills"}]}\n',
        encoding="utf-8",
    )

    results = check_skills_installed(context(tool="gemini"))

    discovery = [result for result in results if result.check == "discovery"]
    assert [result.status for result in discovery] == ["ok"]


@pytest.mark.usefixtures("_install_for_gemini")
def test_gemini_errors_when_skill_manifest_is_invalid_json(gemini_folder, context):
    manifest = gemini_folder / "config" / "skills.json"
    assert manifest.is_file()
    manifest.write_text("{not-json\n", encoding="utf-8")

    results = check_skills_installed(context(tool="gemini"))

    discovery = [result for result in results if result.check == "discovery"]
    assert [result.status for result in discovery] == ["error"]
    assert "could not read" in discovery[0].detail


def test_gemini_skips_duplicates_when_no_single_surface_loads_both_folders(
    home: Path, context
):
    for parent in ("antigravity", "antigravity-cli"):
        skill = home / ".gemini" / parent / "skills" / "personal"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: personal\n---\n", encoding="utf-8")

    results = check_skills_installed(context(tool="gemini"))

    assert ("skills", "duplicates") not in collect_statuses(results)


@pytest.mark.usefixtures("_patch_home")
def test_json_report_and_exit_code_when_nothing_is_installed(capsys, checkout: Path):
    exit_code, report = run_doctor(capsys, "--checkout", str(checkout))

    assert exit_code == 1
    assert not report["ok"]
    assert report["tool"] == "claude"
    assert {tuple(sorted(result)) for result in report["results"]} == {
        ("check", "detail", "fix", "group", "status")
    }


@pytest.mark.usefixtures("_install_for_claude")
def test_doctor_exits_zero_when_setup_is_complete(
    *, capsys, checkout: Path, monkeypatch
):
    # The CLI on PATH depends on the machine running the tests; it is tested above.
    monkeypatch.setattr(
        mstack.doctor,
        "CHECKS",
        [check for check in mstack.doctor.CHECKS if check is not check_cli],
    )

    exit_code, report = run_doctor(capsys, "--checkout", str(checkout))

    assert exit_code == 0, report
    assert report["ok"]


@pytest.mark.usefixtures("_patch_home")
def test_doctor_picks_the_tool_when_only_its_folders_exist(
    *, capsys, checkout: Path, home: Path
):
    (home / ".cursor").mkdir()

    _, report = run_doctor(capsys, "--checkout", str(checkout))

    assert report["tool"] == "cursor"


@pytest.mark.usefixtures("_patch_home")
def test_doctor_picks_gemini_when_its_folder_exists(
    *, capsys, checkout: Path, home: Path
):
    (home / ".gemini").mkdir()

    _, report = run_doctor(capsys, "--checkout", str(checkout))

    assert report["tool"] == "gemini"


def test_version_check_warns_when_a_newer_release_exists(context, origin_with_tag):
    origin_with_tag("v999.0.0")

    results = check_version(context(online=True))

    assert collect_statuses(results) == {("version", "latest"): "warn"}
    assert "v999.0.0" in results[0].detail


def test_version_check_passes_when_checkout_is_on_the_latest_release(
    context, origin_with_tag
):
    origin_with_tag("v0.0.1")

    assert collect_statuses(check_version(context(online=True))) == {
        ("version", "latest"): "ok"
    }


def test_version_check_uses_no_network_when_online_is_not_set(
    context, monkeypatch: pytest.MonkeyPatch
):
    def fail(*_arguments, **_keywords):
        raise AssertionError("doctor used git ls-remote without --online")

    monkeypatch.setattr("mstack.doctor.version.subprocess.run", fail)

    assert not check_version(context())
