from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass
class SkillContext:
    run_id: str
    objective: str
    budget_tokens: int
    metadata: dict[str, Any] = field(default_factory=dict)


class Skill(Protocol):
    name: str

    def execute(self, context: SkillContext, payload: dict[str, Any]) -> dict[str, Any]:
        ...
