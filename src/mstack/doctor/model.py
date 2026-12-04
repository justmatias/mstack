from collections.abc import Callable
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict

from mstack.platform import codex_folder

Status = Literal["ok", "warn", "error"]
REPAIR_FIX = "ask your agent to run the repair skill (/repair in Claude Code)"


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Context(StrictModel):
    """What every check gets: the machine and the checkout under inspection."""

    home: Path
    tool: str
    checkout: Path | None
    online: bool = False

    @property
    def codex(self) -> Path:
        return codex_folder(self.home)


class Result(StrictModel):
    group: str
    check: str
    status: Status
    detail: str
    fix: str | None = None


Check = Callable[[Context], list[Result]]


def install_fix(context: Context) -> str:
    checkout = context.checkout or "<mstack checkout>"
    return f"uv tool install --editable {checkout}"
