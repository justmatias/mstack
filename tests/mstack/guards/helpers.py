from pathlib import Path

GROUPED_SKILL = (
    '---\nname: {name}\ndescription: "Does {name}."\n---\n\n# {name}\n\n'
    "> **Principles (always apply):** (1) **English only**. (2) **Practices, not domain**. "
    "Details: [../sync/references/principles.md](../sync/references/principles.md).\n\n{body}\n"
)


def write_grouped_skill(root: Path, group: str, name: str, body: str = "") -> None:
    folder = root / group / name
    folder.mkdir(parents=True)
    (folder / "SKILL.md").write_text(
        GROUPED_SKILL.format(name=name, body=body), encoding="utf-8"
    )
