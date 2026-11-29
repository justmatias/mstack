from pathlib import Path

import pytest

from mstack.render import FrontmatterError, render_rule, split_frontmatter


def test_rule_renders_as_documented_when_loaded_from_the_repository(
    rule_file: Path, expected_rendering
):
    text = rule_file.read_text()

    rendered = render_rule(text)

    assert rendered == expected_rendering(text)
    assert not rendered.startswith("---")
    assert "## Checks" not in rendered


def test_render_omits_applies_line_when_globs_are_absent():
    rendered = render_rule("---\ndescription: Always\nalwaysApply: true\n---\n# Rule\n")

    assert rendered == "# Rule\n"


def test_render_keeps_section_when_it_follows_checks():
    rendered = render_rule("# Rule\n\n## Checks\n- enforced-by: x\n\n## Notes\nKeep.\n")

    assert rendered == "# Rule\n\n## Notes\nKeep.\n"


def test_render_rejects_frontmatter_when_the_closing_delimiter_is_missing():
    with pytest.raises(FrontmatterError):
        split_frontmatter("---\ndescription: x\n# Rule\n")


def test_upstream_credit_is_kept_in_the_body_when_frontmatter_is_dropped():
    rendered = render_rule(
        "---\n"
        "license: MIT\n"
        "metadata:\n"
        '  adapted-from: "rules/x.mdc in owner/repo."\n'
        '  upstream-license: "MIT, Copyright (c) Someone"\n'
        '  inspired-by-idea: "https://example.com/idea"\n'
        "---\n# Rule\n"
    )

    assert rendered == (
        "# Rule\n\n"
        "Adapted from rules/x.mdc in owner/repo. "
        "License: MIT, Copyright (c) Someone.\n"
        "Inspired by https://example.com/idea\n"
    )
