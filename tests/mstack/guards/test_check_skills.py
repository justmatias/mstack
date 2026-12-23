import json
from pathlib import Path

from tests.conftest import REPOSITORY_ROOT

from .helpers import write_grouped_skill


def test_skills_check_reports_no_issues_when_checking_the_repository(run_mstack):
    completed = run_mstack("skills-check", str(REPOSITORY_ROOT / "skills"), "--json")
    report = json.loads(completed.stdout)

    assert completed.returncode == 0, completed.stderr
    assert report["issues"] == []
    assert "sync" in report["skills"]


def test_name_check_fails_when_the_folder_is_renamed(run_mstack, skills_sandbox: Path):
    (skills_sandbox / "correct").rename(skills_sandbox / "fix-rules")

    completed = run_mstack("skills-check", str(skills_sandbox))

    assert completed.returncode == 1
    assert "[name] 'correct' does not match the folder name" in completed.stderr


def test_skill_check_fails_when_skill_is_invalid(
    run_mstack, skills_sandbox: Path, edit_skill, broken_skill: tuple[str, str, str]
):
    old, new, expected_problem = broken_skill
    edit_skill("sync/SKILL.md", old, new)

    completed = run_mstack("skills-check", str(skills_sandbox))

    assert completed.returncode == 1
    assert expected_problem in completed.stderr


def test_skill_check_passes_when_skill_sets_model_and_effort(
    run_mstack, skills_sandbox: Path, edit_skill
):
    edit_skill("sync/SKILL.md", "name: sync", "name: sync\nmodel: opus\neffort: medium")

    completed = run_mstack("skills-check", str(skills_sandbox), "--json")

    assert completed.returncode == 0, completed.stderr
    assert json.loads(completed.stdout)["issues"] == []


def test_credit_check_fails_when_credit_is_incomplete(
    run_mstack,
    skills_sandbox: Path,
    edit_skill,
    incomplete_credit: tuple[str, str, str],
):
    old, new, expected_problem = incomplete_credit
    edit_skill("correct/SKILL.md", old, new)

    completed = run_mstack("skills-check", str(skills_sandbox))

    assert completed.returncode == 1
    assert f"[credit] {expected_problem}" in completed.stderr


def test_credit_check_fails_when_license_has_no_attribution(
    run_mstack, skills_sandbox: Path, edit_skill
):
    edit_skill("sync/SKILL.md", "name: sync", "name: sync\nlicense: MIT")

    completed = run_mstack("skills-check", str(skills_sandbox))

    assert completed.returncode == 1
    assert "[credit] 'license' without 'adapted-from'" in completed.stderr


def test_skill_check_warns_when_a_reference_is_unlinked(
    run_mstack, skills_sandbox: Path
):
    (skills_sandbox / "sync" / "references" / "orphan.md").write_text("# Orphan\n")

    completed = run_mstack("skills-check", str(skills_sandbox))

    assert completed.returncode == 0, completed.stderr
    assert "orphan.md:1: [unused-files] is linked from nowhere" in completed.stderr


def test_skill_check_warns_when_prose_has_non_ascii_letters(
    run_mstack, skills_sandbox: Path, edit_skill
):
    edit_skill(
        "sync/SKILL.md",
        "Keep the rules folder",
        'Mantené `código` and "señal" out. Keep the rules folder',
    )

    completed = run_mstack("skills-check", str(skills_sandbox))

    assert completed.returncode == 0, completed.stderr
    assert "[english] non-ASCII letters é" in completed.stderr
    assert "ñ" not in completed.stderr
    assert "ó" not in completed.stderr


def test_skill_check_ignores_links_when_they_appear_in_code(
    run_mstack, skills_sandbox: Path, edit_skill
):
    edit_skill(
        "sync/SKILL.md",
        "## Modes",
        "`[x](missing.md)`\n\n```markdown\n[y](missing.md)\n```\n\n## Modes",
    )

    completed = run_mstack("skills-check", str(skills_sandbox))

    assert completed.returncode == 0, completed.stderr


def test_skill_check_skips_mstack_only_checks_when_profile_is_generic(
    run_mstack, skills_sandbox: Path, edit_skill
):
    edit_skill(
        "correct/SKILL.md",
        '  upstream-commit: "e58dd043600587dbaf58ba315e7f2b38373eeb43"\n',
        "",
    )
    edit_skill("repair/SKILL.md", "only reports", "sólo reports")
    edit_skill(
        "integrate/SKILL.md",
        "name: integrate",
        "name: integrate\nallowed-tools: Read\nauthor: someone",
    )

    completed = run_mstack(
        "skills-check", str(skills_sandbox), "--profile", "generic", "--json"
    )
    report = json.loads(completed.stdout)

    assert completed.returncode == 0, completed.stderr
    assert [(entry["check"], entry["severity"]) for entry in report["issues"]] == [
        ("keys", "warning")
    ]


def test_skill_check_fails_when_folder_is_missing(run_mstack, tmp_path: Path):
    completed = run_mstack("skills-check", str(tmp_path / "nowhere"))

    assert completed.returncode == 1
    assert "[folder] is not a folder" in completed.stderr


def test_skill_check_reports_one_skill_when_given_its_folder(
    run_mstack, skills_sandbox: Path
):
    completed = run_mstack("skills-check", str(skills_sandbox / "sync"), "--json")

    assert completed.returncode == 0, completed.stderr
    assert json.loads(completed.stdout)["skills"] == ["sync"]


def test_skill_check_finds_skills_when_folders_are_grouped(
    run_mstack, grouped_skills: Path
):
    write_grouped_skill(grouped_skills, "shipping", "open-pull-request")

    completed = run_mstack("skills-check", str(grouped_skills), "--json")

    assert json.loads(completed.stdout)["skills"] == [
        "open-pull-request",
        "sync",
    ]


def test_skill_check_resolves_links_when_targets_are_in_another_group(
    run_mstack, grouped_skills: Path
):
    write_grouped_skill(
        grouped_skills,
        "shipping",
        "open-pull-request",
        body="See [sync](../sync/SKILL.md).",
    )

    completed = run_mstack("skills-check", str(grouped_skills), "--json")

    assert completed.returncode == 0, completed.stderr
    assert json.loads(completed.stdout)["issues"] == []


def test_link_to_a_missing_skill_fails_when_skills_are_grouped(
    run_mstack, grouped_skills: Path
):
    write_grouped_skill(
        grouped_skills,
        "shipping",
        "open-pull-request",
        body="See [gone](../gone/SKILL.md).",
    )

    completed = run_mstack("skills-check", str(grouped_skills))

    assert completed.returncode == 1
    assert "[links] '../gone/SKILL.md' does not exist" in completed.stderr
