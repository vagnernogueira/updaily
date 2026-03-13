from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime

from agent_runtime.config import AppConfig
from skills.base import SkillContext


@dataclass
class MergeBriefingSkill:
    config: AppConfig
    name: str = "merge_briefing"

    def execute(self, context: SkillContext, payload: dict[str, object]) -> dict[str, object]:
        ingest = payload["ingest"]
        specialists = payload["specialists"]
        timestamp = datetime.now(tz=UTC).strftime("%Y-%m-%d %H:%M:%SZ")

        briefing_lines = [
            "# UpDaily — Bootstrap Report",
            "",
            f"- Run ID: `{context.run_id}`",
            f"- Executado em: {timestamp}",
            f"- Orchestrator model: `{self.config.orchestrator_model}`",
            f"- Specialist model: `{self.config.specialist_model}`",
            f"- Fonte remota carregada: {'sim' if ingest['markdown_loaded'] else 'não'}",
            f"- Nichos detectados: {len(ingest['niches'])}",
            f"- Fontes detectadas: {ingest['source_count']}",
            "",
            "## Estado do baseline",
            "",
            "Este bootstrap valida configuração, inicializa o SQLite, prepara o volume persistente e grava o briefing textual.",
            "Integrações completas com IA, TTS e Telegram continuam desacopladas e entram nas próximas fatias do MVP.",
            "",
            "## Plano de especialistas",
            "",
        ]

        if specialists:
            briefing_lines.extend(
                f"- {item['niche']} → agente `{item['agent']}` ({item['mode']})" for item in specialists
            )
        else:
            briefing_lines.append("- Nenhum nicho detectado; execução mantida em modo bootstrap.")

        warnings = ingest["warnings"]
        briefing_lines.extend(["", "## Avisos", ""])
        if warnings:
            briefing_lines.extend(f"- {warning}" for warning in warnings)
        else:
            briefing_lines.append("- Nenhum aviso registrado.")

        trace = {
            "run_id": context.run_id,
            "objective": context.objective,
            "skills": ["ingest_sources", "merge_briefing", "persist_outputs", "dispatch_telegram"],
            "warnings": warnings,
            "niches": [item["name"] for item in ingest["niches"]],
            "source_count": ingest["source_count"],
        }

        trace_summary = (
            f"bootstrap-complete:niches={len(ingest['niches'])}:sources={ingest['source_count']}:"
            f"delivery=stub"
        )

        return {
            "briefing_markdown": "\n".join(briefing_lines) + "\n",
            "trace": trace,
            "trace_summary": trace_summary,
        }
