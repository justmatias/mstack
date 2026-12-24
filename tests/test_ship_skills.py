import re
from pathlib import Path

import yaml

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SHIP_SKILL = REPOSITORY_ROOT / "skills" / "shipping" / "ship" / "SKILL.md"
SIBLING_SKILL_LINK = re.compile(r"\]\(\.\./([a-z0-9-]+)/SKILL\.md\)")


def test_agent_can_start_the_skill_when_ship_links_to_it():
    linked_names = set(SIBLING_SKILL_LINK.findall(SHIP_SKILL.read_text("utf-8")))
    skill_files = {
        path.parent.name: path for path in REPOSITORY_ROOT.glob("skills/*/*/SKILL.md")
    }

    user_only_names = sorted(
        name
        for name in linked_names
        if yaml.safe_load(skill_files[name].read_text("utf-8").split("---")[1]).get(
            "disable-model-invocation"
        )
    )

    assert "review-loop" in linked_names
    assert user_only_names == []
