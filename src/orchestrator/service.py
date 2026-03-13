from __future__ import annotations

from dataclasses import dataclass

from agent_runtime.config import AppConfig
from skills.base import SkillContext
from skills.dispatch_telegram import DispatchTelegramSkill
from skills.ingest_sources import IngestSourcesSkill
from skills.merge_briefing import MergeBriefingSkill
from skills.persist_outputs import PersistOutputsSkill
from specialists.registry import SpecialistRegistry


@dataclass
class Orchestrator:
    config: AppConfig

    def execute(self, run_id: str) -> dict[str, object]:
        context = SkillContext(
            run_id=run_id,
            objective="bootstrap_daily_briefing",
            budget_tokens=self.config.agent_max_steps * 1_000,
            metadata={
                "orchestrator_model": self.config.orchestrator_model,
                "specialist_model": self.config.specialist_model,
                "agent_ruleset_path": str(self.config.agent_ruleset_path),
            },
        )

        ingest_result = IngestSourcesSkill(self.config).execute(context, {})
        specialists = SpecialistRegistry(self.config.specialist_model).build_plan(ingest_result["niches"])
        briefing_result = MergeBriefingSkill(self.config).execute(
            context,
            {
                "ingest": ingest_result,
                "specialists": specialists,
            },
        )
        persist_result = PersistOutputsSkill(self.config).execute(
            context,
            {
                "briefing_markdown": briefing_result["briefing_markdown"],
                "trace": briefing_result["trace"],
            },
        )
        dispatch_result = DispatchTelegramSkill(self.config).execute(
            context,
            {
                "briefing_markdown": briefing_result["briefing_markdown"],
                "artifact_dir": persist_result["artifact_dir"],
            },
        )

        return {
            "status": "success",
            "items_processed": ingest_result["source_count"],
            "items_sent": 1 if dispatch_result["delivered"] else 0,
            "trace_summary": briefing_result["trace_summary"],
            "artifact_dir": persist_result["artifact_dir"],
            "delivery": dispatch_result,
        }
