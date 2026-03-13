from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SpecialistRegistry:
    specialist_model: str

    def build_plan(self, niches: list[dict[str, object]]) -> list[dict[str, str]]:
        plan: list[dict[str, str]] = []
        for niche in niches:
            plan.append(
                {
                    "niche": str(niche["name"]),
                    "agent": self._slugify(str(niche["name"])),
                    "model": self.specialist_model,
                    "mode": "stub",
                }
            )
        return plan

    @staticmethod
    def _slugify(value: str) -> str:
        return value.lower().replace(" ", "_").replace("/", "_")
