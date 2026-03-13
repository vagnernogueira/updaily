from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from agent_runtime.config import AppConfig
from skills.base import SkillContext


@dataclass
class PersistOutputsSkill:
    config: AppConfig
    name: str = "persist_outputs"

    def execute(self, context: SkillContext, payload: dict[str, object]) -> dict[str, object]:
        dated_dir = self._artifact_dir()
        dated_dir.mkdir(parents=True, exist_ok=True)

        briefing_path = dated_dir / "briefing.md"
        trace_path = dated_dir / "execution-trace.json"

        briefing_path.write_text(str(payload["briefing_markdown"]), encoding="utf-8")
        trace_path.write_text(json.dumps(payload["trace"], ensure_ascii=False, indent=2), encoding="utf-8")

        return {
            "artifact_dir": str(dated_dir),
            "briefing_path": str(briefing_path),
            "trace_path": str(trace_path),
        }

    def _artifact_dir(self) -> Path:
        current_date = datetime.now(tz=UTC).strftime("%Y-%m-%d")
        return self.config.output_dir / current_date
